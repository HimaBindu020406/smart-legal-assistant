"""
Models for the complaints application.
Stores user complaints and generated letters.
"""
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class ComplaintType(models.Model):
    """Model to store complaint types."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    department = models.CharField(max_length=150, help_text="Suggested department for this complaint type")
    icon = models.CharField(max_length=50, default="info", help_text="Font Awesome icon name")
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']


class Complaint(models.Model):
    """Model to store user complaints."""
    
    # User Information
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='complaints')
    user_name = models.CharField(max_length=200, help_text="Full name of the complainant")
    user_email = models.EmailField()
    user_phone = models.CharField(max_length=20, blank=True)
    user_address = models.TextField(blank=True)
    
    # Complaint Details
    complaint_type = models.ForeignKey(ComplaintType, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=300, help_text="Brief title of the complaint")
    description = models.TextField(help_text="Detailed description of the issue")
    incident_date = models.DateField(help_text="Date when the incident occurred")
    incident_location = models.CharField(max_length=300, help_text="Location of the incident")
    
    # Generated Complaint Letter
    generated_complaint = models.TextField(blank=True, help_text="AI-generated formal complaint letter")
    suggested_department = models.CharField(max_length=150, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ('draft', 'Draft'),
            ('generated', 'Generated'),
            ('submitted', 'Submitted'),
            ('closed', 'Closed'),
        ],
        default='draft'
    )
    
    def __str__(self):
        return f"{self.user_name} - {self.title} ({self.get_status_display()})"
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Complaints"


class ComplaintTemplate(models.Model):
    """Model to store predefined complaint templates."""
    complaint_type = models.OneToOneField(ComplaintType, on_delete=models.CASCADE, related_name='template')
    template_text = models.TextField(help_text="Template with placeholders like {name}, {issue}, {date}")
    language = models.CharField(
        max_length=10,
        choices=[
            ('en', 'English'),
            ('hi', 'Hindi'),
            ('es', 'Spanish'),
        ],
        default='en'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.complaint_type.name} - {self.get_language_display()}"
    
    class Meta:
        unique_together = ('complaint_type', 'language')


class SubmittedComplaint(models.Model):
    """Model to track submitted complaints."""
    complaint = models.OneToOneField(Complaint, on_delete=models.CASCADE, related_name='submission')
    submitted_date = models.DateTimeField(auto_now_add=True)
    submitted_to_email = models.EmailField()
    recipient_department = models.CharField(max_length=150)
    submission_method = models.CharField(
        max_length=20,
        choices=[
            ('email', 'Email'),
            ('download', 'Download'),
            ('print', 'Print'),
        ]
    )
    reference_id = models.CharField(max_length=100, unique=True)
    acknowledgment_received = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Submission {self.reference_id} - {self.submitted_date.date()}"
    
    class Meta:
        ordering = ['-submitted_date']
