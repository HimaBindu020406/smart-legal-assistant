# Smart Legal Assistant - Complete Documentation

## 📚 Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [Architecture](#architecture)
4. [Database Schema](#database-schema)
5. [Installation](#installation)
6. [Usage Guide](#usage-guide)
7. [Admin Panel Guide](#admin-panel-guide)
8. [API Reference](#api-reference)
9. [Customization](#customization)
10. [Deployment](#deployment)
11. [Troubleshooting](#troubleshooting)

---

## Overview

**Smart Legal Assistant for Complaint Generation** is a full-stack Django web application designed to help citizens generate professional, formal complaint letters for various legal issues.

### Key Objectives:
- ✅ Make complaint filing accessible and easy
- ✅ Generate professional, formally structured complaint letters
- ✅ Route complaints to appropriate departments
- ✅ Provide secure data storage and tracking
- ✅ Support multiple file formats (PDF, Text)

### Technology Stack:
- **Backend**: Python + Django 4.2
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **PDF Generation**: ReportLab
- **Server**: Django Development Server / Gunicorn (production)

---

## Features

### 1. User Interface
- ✨ Clean, responsive homepage
- ✨ Intuitive complaint creation form
- ✨ Professional styling with Bootstrap 5
- ✨ Mobile-friendly design
- ✨ Real-time form validation

### 2. AI-Based Complaint Generation
- 🤖 Template-based NLP system
- 🤖 Formal language enhancement
- 🤖 Structured letter formatting
- 🤖 Professional tone conversion
- 🤖 Proper complaint structure:
  - Sender details
  - Date
  - Receiver/Department
  - Subject
  - Body (formal)
  - Closing and signature

### 3. Department Suggestion
- 🏢 Auto-routing based on complaint type:
  - **Cybercrime** → Cyber Crime Cell
  - **Consumer** → Consumer Court/Authority
  - **Public** → Municipal Corporation
  - **Labor** → Labour Department
  - **Environmental** → EPA/Pollution Control Board
  - **Harassment** → Police Station
  - **Fraud** → CBI/Fraud Department

### 4. Download Feature
- 📥 PDF generation with ReportLab
- 📥 Text file export (.txt)
- 📥 Proper formatting and styling
- 📥 Timestamp-based filenames
- 📥 Print-ready format

### 5. Database & Storage
- 💾 SQLite3 for reliability
- 💾 User complaint history
- 💾 Generated letter storage
- 💾 Submission tracking
- 💾 Reference ID generation

### 6. Admin Panel
- 🔐 Django admin interface
- 🔐 User and complaint management
- 🔐 Filtering by type, date, status
- 🔐 Search functionality
- 🔐 Bulk actions
- 🔐 Complaint type management

### 7. Authentication
- 👤 User registration
- 👤 Login system
- 👤 Session management
- 👤 Personal dashboard
- 👤 Guest access option
- 👤 Password security

---

## Architecture

### Project Structure

```
complaint_system/
│
├── manage.py                           # Django management script
├── requirements.txt                    # Python dependencies
├── README.md                          # Complete documentation
├── QUICKSTART.md                      # Quick setup guide
├── setup.py                           # Database initialization
├── setup.bat                          # Windows setup script
├── setup.sh                           # Linux/Mac setup script
│
├── complaint_system/                  # Main project package
│   ├── __init__.py
│   ├── settings.py                   # Django configuration
│   ├── urls.py                       # URL routing
│   ├── asgi.py                       # ASGI config
│   ├── wsgi.py                       # WSGI config
│
├── complaints/                        # Main app
│   ├── migrations/                   # Database migrations
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   │
│   ├── templates/                    # HTML templates
│   │   ├── base.html                # Base template
│   │   ├── home.html                # Homepage
│   │   ├── create_complaint.html    # Complaint form
│   │   ├── generate_complaint.html  # Generated letter
│   │   ├── view_complaint.html      # View complaint
│   │   ├── login.html               # Login page
│   │   ├── register.html            # Registration
│   │   ├── dashboard.html           # User dashboard
│   │   ├── about.html               # About page
│   │   ├── 404.html                 # Error pages
│   │   └── 500.html
│   │
│   ├── static/                       # Static files
│   │   ├── css/                     # CSS files
│   │   └── js/                      # JavaScript
│   │
│   ├── __init__.py
│   ├── models.py                    # Database models
│   ├── views.py                     # View logic
│   ├── forms.py                     # Form definitions
│   ├── urls.py                      # App URLs
│   ├── admin.py                     # Admin config
│   ├── apps.py                      # App config
│   ├── complaint_generator.py       # Complaint generation
│   └── file_handler.py              # PDF/Text generation
│
└── db.sqlite3                         # Database (auto-created)
```

### Request Flow

```
User Request
    ↓
URL Router (urls.py)
    ↓
View Handler (views.py)
    ↓
Form Processing (forms.py)
    ↓
Database Operations (models.py)
    ↓
Template Rendering (templates/)
    ↓
HTTP Response
```

---

## Database Schema

### ComplaintType Model
```
- id (Auto PK)
- name (CharField, unique)
- description (TextField)
- department (CharField)
- icon (CharField) - Font Awesome icon
- created_at (auto_now_add)
```

### Complaint Model
```
- id (Auto PK)
- user (FK to User, nullable)
- user_name (CharField)
- user_email (EmailField)
- user_phone (CharField)
- user_address (TextField)
- complaint_type (FK to ComplaintType)
- title (CharField)
- description (TextField)
- incident_date (DateField)
- incident_location (CharField)
- generated_complaint (TextField)
- suggested_department (CharField)
- status (CharField: draft, generated, submitted, closed)
- created_at (auto_now_add)
- updated_at (auto_now)
```

### ComplaintTemplate Model
```
- id (Auto PK)
- complaint_type (OneToOne to ComplaintType)
- template_text (TextField)
- language (CharField: en, hi, es)
- created_at (auto_now_add)
- updated_at (auto_now)
```

### SubmittedComplaint Model
```
- id (Auto PK)
- complaint (OneToOne to Complaint)
- submitted_date (auto_now_add)
- submitted_to_email (EmailField)
- recipient_department (CharField)
- submission_method (CharField: email, download, print)
- reference_id (CharField, unique)
- acknowledgment_received (BooleanField)
```

---

## Installation

### Requirements
- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### Automated Setup (Recommended)

#### Windows:
```bash
cd complaint_system
setup.bat
```

#### Linux/Mac:
```bash
cd complaint_system
bash setup.sh
```

### Manual Setup

#### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

Dependencies installed:
- Django==4.2.0
- reportlab==4.0.9
- python-dateutil==2.8.2

#### 2. Create Migrations
```bash
python manage.py makemigrations
```

#### 3. Apply Migrations
```bash
python manage.py migrate
```

#### 4. Create Superuser
```bash
python manage.py createsuperuser
```

Enter:
- Username: (your choice)
- Email: (your email)
- Password: (secure password)

#### 5. Initialize Complaint Types
```bash
python setup.py
```

Creates predefined complaint types:
- Cybercrime
- Consumer Complaint
- Public Grievance
- Labor Issue
- Environmental
- Harassment
- Fraud

#### 6. Run Server
```bash
python manage.py runserver
```

Access at: http://127.0.0.1:8000

---

## Usage Guide

### For Regular Users

#### 1. Create a Complaint

**Path**: Home → "New Complaint"

**Steps**:
1. Fill in your personal information:
   - Full Name
   - Email Address
   - Phone Number (optional)
   - Address (optional)

2. Enter complaint details:
   - Select complaint type
   - Enter complaint title
   - Provide detailed description
   - Enter incident date
   - Specify incident location

3. Click "Generate Complaint Letter"

**Form Validation**:
- Name and email are required
- Complaint type must be selected
- Description must be substantial
- Incident date and location required

#### 2. Review Generated Complaint

**Path**: After form submission

**Features**:
- Preview formal letter
- See suggested department
- Download options (PDF/TXT)
- Submit to department button
- Create another complaint link

#### 3. Download Complaint

**Options**:
- **PDF Format**: Professional formatting with headers
- **Text Format**: Plain text with formatting

**Filename Format**: 
```
complaint_[title]_[timestamp].pdf
complaint_[title]_[timestamp].txt
```

#### 4. Submit Complaint

**Methods**:
1. **Manual Download & Print**: Download and print to submit physically
2. **Email**: Attach downloaded file and send
3. **Online Portal**: Use department's online system

#### 5. Track Complaints (Registered Users)

**Path**: Login → Dashboard

**Features**:
- View all complaints
- Filter by status
- Track creation date
- See complaint details
- Download links

### For New Users (Registration)

**Path**: "Register" button in navbar

**Steps**:
1. Enter first and last name
2. Choose username
3. Enter email
4. Enter password (min 8 characters recommended)
5. Confirm password
6. Click "Create Account"

**After Registration**:
- Automatically logged in
- Redirected to homepage
- Can access dashboard

### For Returning Users (Login)

**Path**: "Login" button in navbar

**Steps**:
1. Enter username
2. Enter password
3. Click "Login"

**Features**:
- "Remember Me" functionality
- Forgot password option
- Registration link if no account

---

## Admin Panel Guide

### Accessing Admin Panel

**URL**: http://127.0.0.1:8000/admin/

**Login**: Use superuser credentials created during setup

### Admin Dashboard Overview

**Sections**:
- Complaints (View, Filter, Search)
- Complaint Types (CRUD operations)
- Complaint Templates (Multilingual)
- Submitted Complaints (Track submissions)
- Users (User management)

### Managing Complaints

#### View Complaints
1. Click "Complaints" in left sidebar
2. See list of all complaints
3. Click complaint to edit details

#### Filter Complaints
By Status:
- Draft
- Generated
- Submitted
- Closed

By Type:
- Cybercrime
- Consumer
- Public Grievance
- etc.

By Date:
- Today
- This week
- This month
- Custom date range

#### Search Complaints
- Complainant name
- Email address
- Complaint title
- Description keywords

#### Bulk Actions
- Mark as Submitted
- Mark as Closed
- Update status

#### Edit Complaint
1. Click on complaint
2. Edit any field
3. View generated letter
4. Update status
5. Save changes

### Managing Complaint Types

#### Add New Type
1. Click "Complaint Types"
2. Click "Add Complaint Type"
3. Enter:
   - Name
   - Description
   - Department
   - Icon (Font Awesome name)
4. Save

#### Edit Type
1. Click on existing type
2. Modify details
3. Save changes

#### Delete Type
1. Select type(s)
2. Choose "Delete" action
3. Confirm deletion

### User Management

#### View Users
- See all registered users
- User creation date
- Last login info

#### Manage User Permissions
- Set staff status
- Grant superuser access
- Manage group permissions

---

## API Reference

### Public Endpoints

#### 1. Homepage
```
GET /
Response: Homepage with complaint statistics
```

#### 2. About Page
```
GET /about/
Response: About page with features and FAQs
```

#### 3. Create Complaint
```
GET /create/
Response: Complaint form

POST /create/
Params: Form data (name, email, complaint_type, etc.)
Response: Redirect to generate page
```

#### 4. Generate Complaint
```
GET /complaints/<id>/generate/
Response: Generated complaint letter display
```

#### 5. View Complaint
```
GET /complaints/<id>/view/
Response: Full complaint details
```

#### 6. Download Complaint
```
GET /complaints/<id>/download/txt/
Response: Text file download

GET /complaints/<id>/download/pdf/
Response: PDF file download
```

#### 7. Department Suggestion (AJAX)
```
GET /api/department-suggestion/?type=<complaint_type>
Response: JSON
{
  "department": "Cyber Crime Cell",
  "address": "...",
  "contact": "..."
}
```

### Authentication Endpoints

#### 8. Register
```
GET /register/
Response: Registration form

POST /register/
Params: username, email, password, first_name, last_name
Response: Redirect to home (auto-login)
```

#### 9. Login
```
GET /login/
Response: Login form

POST /login/
Params: username, password
Response: Redirect to dashboard or next page
```

#### 10. Logout
```
GET /logout/
Response: Redirect to home
```

### Protected Endpoints

#### 11. Dashboard
```
GET /dashboard/
Auth: Required
Response: User's complaints list with filters
```

#### 12. Submit Complaint
```
POST /complaints/<id>/submit/
Auth: Required
Headers: X-CSRFToken
Response: JSON
{
  "success": true,
  "reference_id": "COMP-20260429120000-ABC123",
  "message": "Complaint submitted successfully!"
}
```

### Admin Endpoints

#### 13. Admin Panel
```
GET /admin/
Auth: Superuser
Response: Admin dashboard
```

---

## Customization

### 1. Add Custom Complaint Type

#### In Admin Panel:
1. Go to /admin/
2. Click "Complaint Types"
3. Click "Add Complaint Type"
4. Fill in details

#### Or via Django Shell:
```python
python manage.py shell

from complaints.models import ComplaintType

ComplaintType.objects.create(
    name='Custom Issue',
    description='Custom description',
    department='Custom Department',
    icon='custom-icon'
)
```

### 2. Customize Letter Template

#### Edit complaint_generator.py:
```python
FORMAL_BODY_TEMPLATE = """
Your custom template here
{name}, {email}, {description}, etc.
"""
```

### 3. Change Colors/Styling

#### Edit base.html CSS:
```html
<style>
    :root {
        --primary-color: #your-color;
        --secondary-color: #your-color;
        /* ... */
    }
</style>
```

### 4. Add Multilingual Support

#### Create new language:
1. ComplaintTemplate model supports multiple languages
2. Add language choice in models.py
3. Create templates for each language
4. Add language selector in template

### 5. Email Configuration

#### Edit settings.py:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
```

### 6. Add New Fields to Complaint

#### In models.py:
```python
# Add field to Complaint model
custom_field = models.CharField(max_length=200, blank=True)

# In forms.py
# Add to ComplaintForm fields list

# Create migration
python manage.py makemigrations
python manage.py migrate
```

---

## Deployment

### For Production

#### 1. Security Settings

**settings.py**:
```python
DEBUG = False
SECRET_KEY = 'generate-new-secret-key'
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

#### 2. Database Setup

Use PostgreSQL instead of SQLite:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'complaint_system_db',
        'USER': 'db_user',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

#### 3. Web Server (Gunicorn)

```bash
pip install gunicorn
gunicorn complaint_system.wsgi:application --bind 0.0.0.0:8000
```

#### 4. Reverse Proxy (Nginx)

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
    }
    
    location /static/ {
        alias /path/to/staticfiles/;
    }
    
    location /media/ {
        alias /path/to/media/;
    }
}
```

#### 5. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

#### 6. SSL Certificate

Use Let's Encrypt:
```bash
certbot --nginx -d yourdomain.com
```

---

## Troubleshooting

### Issue: Port 8000 Already in Use

**Solution**:
```bash
python manage.py runserver 8001
# Or find and kill process on port 8000
```

### Issue: Database Locked

**Solution**:
```bash
# Delete old database
rm db.sqlite3
# Run migrations
python manage.py migrate
```

### Issue: Static Files Not Loading

**Solution**:
```bash
python manage.py collectstatic --clear --noinput
```

### Issue: Template Not Found

**Solution**:
1. Verify template exists in correct directory
2. Check TEMPLATES setting in settings.py
3. Ensure app is in INSTALLED_APPS

### Issue: Permission Denied (Linux/Mac)

**Solution**:
```bash
chmod +x setup.sh manage.py
# Or use python directly
python manage.py runserver
```

### Issue: Module Not Found

**Solution**:
```bash
pip install -r requirements.txt
# Or install individually
pip install Django==4.2.0
pip install reportlab==4.0.9
```

### Issue: Migrations Conflict

**Solution**:
```bash
python manage.py makemigrations --merge
python manage.py migrate
```

### Issue: Login Not Working

**Solutions**:
1. Clear browser cookies
2. Check if user exists: `python manage.py shell`
3. Reset password or create new user

### Issue: PDF Download Fails

**Solutions**:
1. Verify reportlab installed: `pip install reportlab`
2. Check permissions on media directory
3. Ensure complaint has generated_complaint content

---

## Performance Optimization

### Database Queries
```python
# Use select_related for ForeignKey
queryset.select_related('complaint_type')

# Use prefetch_related for reverse relations
queryset.prefetch_related('complaints')
```

### Caching
```python
# Cache complaint types
from django.core.cache import cache
cache.set('complaint_types', ComplaintType.objects.all(), 3600)
```

### Static Files
- Use CDN for Bootstrap and Font Awesome
- Minify CSS and JavaScript
- Enable gzip compression

---

## Support & Maintenance

### Regular Maintenance

**Weekly**:
- Check logs for errors
- Monitor database size

**Monthly**:
- Review complaints
- Update complaint types if needed
- Check security updates

**Quarterly**:
- Database backup
- Security audit
- Performance review

### Getting Help

1. Check README.md
2. Review Django documentation
3. Check Stack Overflow for Django issues
4. Contact developer/team

---

## Version History

- **v1.0.0** (2026-04-29)
  - Initial release
  - Core features implemented
  - PDF generation
  - User authentication
  - Admin panel

---

## License

This project is provided as-is for educational and legal assistance purposes.

## Disclaimer

This tool generates formal complaint letters based on user input. Users should review generated letters carefully before submission. This is not a substitute for professional legal advice.

---

**Last Updated**: 2026-04-29  
**Status**: Production Ready ✅
