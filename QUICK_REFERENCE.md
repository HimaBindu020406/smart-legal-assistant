# Quick Reference Guide - Django Commands & URLs

## 🚀 Installation & Setup Commands

```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Create database migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Initialize complaint types
python setup.py

# Run development server
python manage.py runserver

# Run on specific port
python manage.py runserver 8001

# Deactivate virtual environment
deactivate
```

---

## 📍 URL Routes

### Public URLs
```
Home Page
http://127.0.0.1:8000/

About Page
http://127.0.0.1:8000/about/

Create Complaint
http://127.0.0.1:8000/create/

Generate Complaint
http://127.0.0.1:8000/complaints/<id>/generate/

View Complaint
http://127.0.0.1:8000/complaints/<id>/view/

Download as Text
http://127.0.0.1:8000/complaints/<id>/download/txt/

Download as PDF
http://127.0.0.1:8000/complaints/<id>/download/pdf/
```

### Authentication URLs
```
Register
http://127.0.0.1:8000/register/

Login
http://127.0.0.1:8000/login/

Logout
http://127.0.0.1:8000/logout/

Dashboard
http://127.0.0.1:8000/dashboard/
```

### API Endpoints
```
Get Department Suggestion
http://127.0.0.1:8000/api/department-suggestion/?type=cybercrime
```

### Admin URLs
```
Admin Panel
http://127.0.0.1:8000/admin/

Add Complaint Type
http://127.0.0.1:8000/admin/complaints/complainttype/add/

View Complaints
http://127.0.0.1:8000/admin/complaints/complaint/
```

---

## 🛠️ Django Management Commands

```bash
# Database Operations
python manage.py makemigrations
python manage.py migrate
python manage.py migrate [app_name]
python manage.py migrate [app_name] [migration_number]
python manage.py migrate --fake-initial
python manage.py showmigrations
python manage.py sqlmigrate complaints 0001

# User & Auth
python manage.py createsuperuser
python manage.py changepassword [username]

# Shell & Testing
python manage.py shell
python manage.py test
python manage.py test complaints

# Static Files
python manage.py collectstatic
python manage.py collectstatic --clear
python manage.py findstatic [file_name]

# Utilities
python manage.py runserver [port]
python manage.py check
python manage.py dbshell
python manage.py flush
python manage.py dumpdata > backup.json
python manage.py loaddata backup.json

# Development
python manage.py graph_models
python manage.py runserver_plus [port]
```

---

## 📊 Django Shell Commands

```python
python manage.py shell

# Complaints operations
from complaints.models import Complaint, ComplaintType

# View all complaints
Complaint.objects.all()

# View specific complaint
complaint = Complaint.objects.get(id=1)

# Create new complaint type
ComplaintType.objects.create(
    name='New Type',
    description='Description',
    department='Department',
    icon='icon-name'
)

# Filter complaints by status
Complaint.objects.filter(status='draft')

# Count complaints
Complaint.objects.count()

# Delete complaint
complaint.delete()

# Update complaint
complaint.status = 'closed'
complaint.save()

# Exit shell
exit()
```

---

## 📝 Common Workflows

### Create a Test Complaint Programmatically

```python
python manage.py shell

from complaints.models import Complaint, ComplaintType

# Get complaint type
complaint_type = ComplaintType.objects.first()

# Create complaint
complaint = Complaint.objects.create(
    user_name='John Doe',
    user_email='john@example.com',
    user_phone='1234567890',
    user_address='123 Main St',
    complaint_type=complaint_type,
    title='Test Complaint',
    description='This is a test complaint',
    incident_date='2026-04-29',
    incident_location='New York',
    status='draft'
)

# Generate complaint letter
from complaints.complaint_generator import ComplaintGenerator
result = ComplaintGenerator.generate_complaint({
    'name': complaint.user_name,
    'email': complaint.user_email,
    'phone': complaint.user_phone,
    'address': complaint.user_address,
    'complaint_type': complaint_type.name,
    'title': complaint.title,
    'description': complaint.description,
    'incident_date': complaint.incident_date.strftime('%d-%m-%Y'),
    'incident_location': complaint.incident_location,
})

# Save generated letter
complaint.generated_complaint = result['complaint_letter']
complaint.suggested_department = result['suggested_department']
complaint.status = 'generated'
complaint.save()

exit()
```

---

## 🐛 Debugging Tips

### Enable Debug Toolbar

```python
# settings.py
INSTALLED_APPS += ['debug_toolbar']
MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']
INTERNAL_IPS = ['127.0.0.1']

# urls.py
from django.conf import settings
if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns
```

### View SQL Queries

```python
python manage.py shell

from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as queries:
    list(Complaint.objects.all())

for query in queries:
    print(query['sql'])
```

### Logging

```python
import logging
logger = logging.getLogger(__name__)

logger.debug('Debug message')
logger.info('Info message')
logger.warning('Warning message')
logger.error('Error message')
logger.critical('Critical message')
```

---

## 📚 File Editing Locations

### To Change Colors
**File**: `complaints/templates/base.html`
```html
<style>
    :root {
        --primary-color: #2c3e50;
        --secondary-color: #3498db;
        /* ... */
    }
</style>
```

### To Change Logo
**File**: `complaints/templates/base.html`
```html
<a class="navbar-brand" href="{% url 'home' %}">
    <i class="fas fa-scale-balanced"></i> Your App Name
</a>
```

### To Add Fields to Form
**File**: `complaints/models.py` and `complaints/forms.py`
```python
# Add to model
new_field = models.CharField(max_length=200)

# Add to form
'new_field',  # in fields list
```

### To Change Complaint Template
**File**: `complaints/complaint_generator.py`
```python
FORMAL_BODY_TEMPLATE = """Your custom template"""
```

---

## 🔐 Security Commands

```bash
# Check for security issues
python manage.py check --deploy

# Change SECRET_KEY
python manage.py shell
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
exit()

# Then update settings.py
```

---

## 📦 Dependency Management

```bash
# List all packages
pip list

# Update all packages
pip install --upgrade -r requirements.txt

# Freeze current dependencies
pip freeze > requirements.txt

# Install specific version
pip install Django==4.2.0

# Install from requirements
pip install -r requirements.txt
```

---

## 🚀 Deployment Commands

```bash
# Production checks
python manage.py check --deploy

# Collect static files
python manage.py collectstatic --noinput

# Optimize database
python manage.py optimize

# Run with Gunicorn
gunicorn complaint_system.wsgi:application --bind 0.0.0.0:8000

# Run with multiple workers
gunicorn complaint_system.wsgi:application --workers 4 --bind 0.0.0.0:8000
```

---

## 📋 Model Queries Cheat Sheet

```python
from complaints.models import Complaint, ComplaintType

# Get all
Complaint.objects.all()

# Get first
Complaint.objects.first()

# Get by ID
Complaint.objects.get(id=1)

# Filter
Complaint.objects.filter(status='draft')
Complaint.objects.filter(complaint_type__name='Cybercrime')

# Exclude
Complaint.objects.exclude(status='closed')

# Count
Complaint.objects.count()
Complaint.objects.filter(status='draft').count()

# Order
Complaint.objects.all().order_by('-created_at')

# Distinct
Complaint.objects.values('user_email').distinct()

# Aggregate
from django.db.models import Count
Complaint.objects.aggregate(total=Count('id'))

# Exists
Complaint.objects.filter(id=1).exists()

# Values
Complaint.objects.values('id', 'user_name')

# Create
Complaint.objects.create(user_name='Test', ...)

# Update
Complaint.objects.filter(id=1).update(status='closed')

# Delete
Complaint.objects.filter(status='closed').delete()

# Bulk create
Complaint.objects.bulk_create([
    Complaint(...),
    Complaint(...),
])
```

---

## 📱 Browser DevTools

### Check Network Requests
```javascript
// In browser console
fetch('/api/department-suggestion/?type=cybercrime')
  .then(r => r.json())
  .then(data => console.log(data))
```

### Test Form Validation
```javascript
// Submit form without proper data
// Check browser console for error messages
```

---

## 📊 Admin Customization

### Add Filters
```python
# complaints/admin.py
list_filter = ['status', 'complaint_type', 'created_at']
```

### Add Search
```python
search_fields = ['user_name', 'user_email', 'title']
```

### Add Actions
```python
def mark_as_submitted(self, request, queryset):
    queryset.update(status='submitted')
```

---

## 🎯 Quick Testing Checklist

- [ ] Create complaint without login
- [ ] Generate complaint letter
- [ ] Download as PDF
- [ ] Download as TXT
- [ ] Register new user
- [ ] Login
- [ ] Create complaint as logged-in user
- [ ] View dashboard
- [ ] Access admin panel
- [ ] Add new complaint type
- [ ] Filter complaints
- [ ] Check email validation
- [ ] Try invalid date format

---

## 📞 Emergency Commands

```bash
# Reset everything
python manage.py flush
python manage.py migrate

# Clear cache
python manage.py clear_cache

# Check database integrity
python manage.py dbshell
.schema

# Kill stuck processes (Linux)
lsof -ti:8000 | xargs kill -9

# Find port usage (Windows)
netstat -ano | findstr :8000
```

---

**Save this file for quick reference!** 📌

---

Last Updated: 2026-04-29
