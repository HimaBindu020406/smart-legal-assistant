"""
Views for the complaints application.
Handles complaint creation, generation, and file downloads.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from django.contrib import messages
from django.db.models import Q
import uuid
import logging

from .models import Complaint, ComplaintType, SubmittedComplaint
from .forms import ComplaintForm, UserRegistrationForm, UserLoginForm
from .complaint_generator import ComplaintGenerator
from .file_handler import FileGenerator, FilenameGenerator

logger = logging.getLogger(__name__)


# ============================================================================
# Public Views
# ============================================================================

def home(request):
    """
    Home page view.
    Displays overview of the application and complaint statistics.
    """
    complaint_types = ComplaintType.objects.all()
    total_complaints = Complaint.objects.count()
    today_complaints = Complaint.objects.filter(
        created_at__date=timezone.now().date()
    ).count()
    
    context = {
        'complaint_types': complaint_types,
        'total_complaints': total_complaints,
        'today_complaints': today_complaints,
    }
    return render(request, 'home.html', context)


def about(request):
    """About page."""
    return render(request, 'about.html')


# ============================================================================
# Complaint Views
# ============================================================================

def create_complaint(request):
    """
    Create a new complaint.
    Handles both GET (form display) and POST (form submission).
    """
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            if request.user.is_authenticated:
                complaint.user = request.user
            complaint.status = 'draft'
            complaint.save()
            
            logger.info(f"Complaint created: {complaint.id} by {complaint.user_name}")
            
            # Redirect to complaint generation page
            return redirect('generate_complaint', complaint_id=complaint.id)
    else:
        form = ComplaintForm()
    
    complaint_types = ComplaintType.objects.all()
    context = {
        'form': form,
        'complaint_types': complaint_types,
    }
    return render(request, 'create_complaint.html', context)


def get_department_suggestion(request):
    """
    AJAX endpoint to get department suggestion for a complaint type.
    """
    complaint_type = request.GET.get('type', '')
    suggestion = ComplaintGenerator.get_suggestion_for_type(complaint_type)
    
    return JsonResponse({
        'department': suggestion['department'],
        'address': suggestion['address'],
        'contact': suggestion['contact']
    })


def generate_complaint(request, complaint_id):
    """
    Generate formal complaint letter from submitted form.
    """
    complaint = get_object_or_404(Complaint, id=complaint_id)
    
    # Check if user is authorized
    if complaint.user and complaint.user != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to access this complaint.")
        return redirect('home')
    
    # Generate complaint if not already generated
    if not complaint.generated_complaint:
        user_data = {
            'name': complaint.user_name,
            'email': complaint.user_email,
            'phone': complaint.user_phone,
            'address': complaint.user_address,
            'complaint_type': complaint.complaint_type.name if complaint.complaint_type else 'other',
            'title': complaint.title,
            'description': complaint.description,
            'incident_date': complaint.incident_date.strftime('%d-%m-%Y'),
            'incident_location': complaint.incident_location,
        }
        
        result = ComplaintGenerator.generate_complaint(user_data)
        complaint.generated_complaint = result['complaint_letter']
        complaint.suggested_department = result['suggested_department']
        complaint.status = 'generated'
        complaint.save()
        
        logger.info(f"Complaint generated: {complaint.id}")
    
    context = {
        'complaint': complaint,
    }
    return render(request, 'generate_complaint.html', context)


def view_complaint(request, complaint_id):
    """View a generated complaint."""
    complaint = get_object_or_404(Complaint, id=complaint_id)
    
    # Check authorization
    if complaint.user and complaint.user != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to access this complaint.")
        return redirect('home')
    
    context = {
        'complaint': complaint,
    }
    return render(request, 'view_complaint.html', context)


@require_http_methods(["POST"])
def submit_complaint(request, complaint_id):
    """Submit a complaint via email."""
    complaint = get_object_or_404(Complaint, id=complaint_id)
    
    # Check authorization
    if complaint.user and complaint.user != request.user and not request.user.is_staff:
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    
    if not complaint.generated_complaint:
        return JsonResponse({'error': 'Complaint not generated yet'}, status=400)
    
    try:
        # Create submission record
        reference_id = f"COMP-{timezone.now().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:6].upper()}"
        
        submission = SubmittedComplaint.objects.create(
            complaint=complaint,
            submitted_to_email=complaint.user_email,
            recipient_department=complaint.suggested_department,
            submission_method='email',
            reference_id=reference_id,
        )
        
        complaint.status = 'submitted'
        complaint.save()
        
        # TODO: Send email with complaint content
        logger.info(f"Complaint submitted: {complaint.id} with reference {reference_id}")
        
        return JsonResponse({
            'success': True,
            'reference_id': reference_id,
            'message': 'Complaint submitted successfully!'
        })
    
    except Exception as e:
        logger.error(f"Error submitting complaint: {str(e)}")
        return JsonResponse({'error': str(e)}, status=500)


# ============================================================================
# File Download Views
# ============================================================================

def download_complaint(request, complaint_id, file_format='txt'):
    """
    Download complaint as PDF or text file.
    
    Args:
        complaint_id: ID of the complaint
        file_format: 'pdf' or 'txt'
    """
    complaint = get_object_or_404(Complaint, id=complaint_id)
    
    # Check authorization
    if complaint.user and complaint.user != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to download this complaint.")
        return redirect('home')
    
    if not complaint.generated_complaint:
        messages.error(request, "Complaint not generated yet.")
        return redirect('generate_complaint', complaint_id=complaint_id)
    
    complaint_data = {
        'complaint_letter': complaint.generated_complaint,
        'suggested_department': complaint.suggested_department,
        'user_name': complaint.user_name,
        'title': complaint.title,
    }
    
    try:
        if file_format.lower() == 'pdf':
            file_obj = FileGenerator.generate_pdf_file(complaint_data)
            filename = FilenameGenerator.get_complaint_filename(complaint.title, 'pdf')
            response = HttpResponse(file_obj.getvalue(), content_type='application/pdf')
        else:  # txt
            file_obj = FileGenerator.generate_txt_file(complaint_data)
            filename = FilenameGenerator.get_complaint_filename(complaint.title, 'txt')
            response = HttpResponse(file_obj.getvalue(), content_type='text/plain')
        
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        
        logger.info(f"Complaint downloaded: {complaint.id} as {file_format}")
        
        return response
    
    except Exception as e:
        logger.error(f"Error generating file: {str(e)}")
        messages.error(request, f"Error generating file: {str(e)}")
        return redirect('view_complaint', complaint_id=complaint_id)


# ============================================================================
# Authentication Views
# ============================================================================

def register(request):
    """User registration."""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            try:
                user = User.objects.create_user(
                    username=form.cleaned_data['username'],
                    email=form.cleaned_data['email'],
                    password=form.cleaned_data['password'],
                    first_name=form.cleaned_data['first_name'],
                    last_name=form.cleaned_data['last_name'],
                )
                
                # Log user in
                login(request, user)
                messages.success(request, 'Registration successful! Welcome!')
                logger.info(f"User registered: {user.username}")
                
                return redirect('home')
            except Exception as e:
                messages.error(request, f"Error during registration: {str(e)}")
                logger.error(f"Registration error: {str(e)}")
    else:
        form = UserRegistrationForm()
    
    return render(request, 'register.html', {'form': form})


def user_login(request):
    """User login."""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                logger.info(f"User logged in: {user.username}")
                
                next_page = request.GET.get('next', 'home')
                return redirect(next_page)
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    
    return render(request, 'login.html', {'form': form})


def user_logout(request):
    """User logout."""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


# ============================================================================
# User Dashboard Views
# ============================================================================

@login_required(login_url='login')
def dashboard(request):
    """User dashboard - view their complaints."""
    complaints = request.user.complaints.all().order_by('-created_at')
    
    # Filter by status if requested
    status_filter = request.GET.get('status')
    if status_filter:
        complaints = complaints.filter(status=status_filter)
    
    # Statistics
    total = complaints.count()
    draft = complaints.filter(status='draft').count()
    generated = complaints.filter(status='generated').count()
    submitted = complaints.filter(status='submitted').count()
    
    context = {
        'complaints': complaints,
        'total': total,
        'draft': draft,
        'generated': generated,
        'submitted': submitted,
        'status_filter': status_filter,
    }
    return render(request, 'dashboard.html', context)


# ============================================================================
# Error Views
# ============================================================================

def custom_404(request, exception=None):
    """Custom 404 error page."""
    return render(request, '404.html', status=404)


def custom_500(request):
    """Custom 500 error page."""
    return render(request, '500.html', status=500)
