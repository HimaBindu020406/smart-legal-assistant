# Smart Legal Assistant for Complaint Generation

A full-stack Django web application that helps users generate formal complaint letters for various legal issues including cybercrime, consumer complaints, and public grievances.

## Features

✨ **AI-Powered Complaint Generation**
- Converts user input into professionally formatted complaint letters
- Uses template-based NLP for intelligent text enhancement
- Formal, legally appropriate language generation

🏢 **Smart Department Suggestion**
- Automatically suggests appropriate authority based on complaint type
- Covers Cybercrime, Consumer, Public Issues, Labor, Environmental, and more
- Quick routing to correct jurisdiction

📥 **Multi-Format Download**
- Download complaints as PDF files
- Export as plain text files
- Easy printing and submission

👤 **User Authentication**
- User registration and login system
- Personal complaint dashboard
- Complaint history tracking

🔒 **Secure Data Storage**
- SQLite database for complaint records
- User data protection
- Admin panel for management

📊 **Admin Dashboard**
- Django admin interface
- Filter complaints by type and date
- Complaint management and tracking

## Technical Stack

- **Backend**: Django 4.2
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **PDF Generation**: ReportLab
- **Server**: Django Development Server

## Project Structure

```
complaint_system/
├── manage.py
├── complaint_system/
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── asgi.py
│   └── wsgi.py
├── complaints/
│   ├── models.py            # Database models
│   ├── views.py             # View logic
│   ├── forms.py             # Form definitions
│   ├── urls.py              # App URLs
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── complaint_generator.py    # AI complaint generation logic
│   ├── file_handler.py      # PDF/Text file generation
│   ├── migrations/          # Database migrations
│   ├── templates/           # HTML templates
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── create_complaint.html
│   │   ├── generate_complaint.html
│   │   ├── view_complaint.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   ├── about.html
│   │   ├── 404.html
│   │   └── 500.html
│   └── static/
│       ├── css/
│       └── js/
├── requirements.txt         # Python dependencies
└── db.sqlite3              # SQLite database (generated)
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Steps

1. **Clone/Download the project**
   ```bash
   cd "Ai- Powered Complain Drafting and Submission\complaint_system"
   ```

2. **Create a virtual environment** (Optional but recommended)
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create the database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (Admin)**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create an admin account.

6. **Load initial complaint types** (Optional)
   ```bash
   python manage.py shell
   ```
   Then run:
   ```python
   from complaints.models import ComplaintType
   
   types = [
       {'name': 'Cybercrime', 'description': 'Online fraud, hacking, phishing', 'department': 'Cyber Crime Cell', 'icon': 'shield-alt'},
       {'name': 'Consumer Complaint', 'description': 'Defective products, unfair practices', 'department': 'Consumer Protection Authority', 'icon': 'shopping-cart'},
       {'name': 'Public Grievance', 'description': 'Municipal issues, infrastructure problems', 'department': 'Municipal Corporation', 'icon': 'home'},
       {'name': 'Labor Issue', 'description': 'Workplace harassment, wage disputes', 'department': 'Labour Department', 'icon': 'briefcase'},
       {'name': 'Environmental', 'description': 'Pollution, environmental violations', 'department': 'Environmental Protection Authority', 'icon': 'leaf'},
       {'name': 'Harassment', 'description': 'Personal harassment or threats', 'department': 'Local Police Station', 'icon': 'exclamation-circle'},
       {'name': 'Fraud', 'description': 'Financial fraud, scams', 'department': 'Fraud Investigation Department', 'icon': 'exclamation-triangle'},
   ]
   
   for t in types:
       ComplaintType.objects.get_or_create(**t)
   
   exit()
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```
   Open your browser and go to: `http://127.0.0.1:8000`

## Usage

### For Users

1. **Create a Complaint**
   - Click "New Complaint" on the homepage
   - Fill in your details and complaint information
   - Click "Generate Complaint Letter"

2. **View Generated Letter**
   - Review your formally generated complaint
   - Check the suggested department

3. **Download**
   - Download as PDF or Text
   - Print if needed

4. **Submit**
   - Submit to the suggested department
   - Keep reference ID for tracking

### For Admins

1. **Access Admin Panel**
   - Go to `http://127.0.0.1:8000/admin/`
   - Login with superuser credentials

2. **View Complaints**
   - See all filed complaints
   - Filter by type, status, or date

3. **Manage Complaint Types**
   - Add new complaint types
   - Define departments and descriptions

## Database Models

### Complaint
Stores user complaints and generated letters
- Complainant information (name, email, phone, address)
- Complaint details (type, title, description)
- Incident details (date, location)
- Generated formal letter
- Status tracking

### ComplaintType
Predefined complaint categories
- Name and description
- Associated department
- Icon for UI display

### ComplaintTemplate
Template-based letter generation
- Multilingual support (English, Hindi, Spanish)
- Customizable templates per complaint type

### SubmittedComplaint
Tracks submitted complaints
- Reference ID
- Submission method
- Acknowledgment status

## API Endpoints

### Public Endpoints
- `GET /` - Homepage
- `GET /about/` - About page
- `GET /create/` - Create complaint form
- `POST /create/` - Submit complaint
- `GET /complaints/<id>/generate/` - Generate letter
- `GET /complaints/<id>/view/` - View complaint
- `GET /complaints/<id>/download/txt/` - Download as text
- `GET /complaints/<id>/download/pdf/` - Download as PDF
- `GET /api/department-suggestion/?type=<type>` - Get department info

### Auth Endpoints
- `GET/POST /register/` - User registration
- `GET/POST /login/` - User login
- `GET /logout/` - User logout
- `GET /dashboard/` - User dashboard (requires login)

## Configuration

### Email Setup (Optional)
To enable email sending, update `settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

### Security Settings
- Change `SECRET_KEY` in production
- Set `DEBUG = False` in production
- Update `ALLOWED_HOSTS`
- Use HTTPS in production

## Features Implemented

✅ User Interface
- Clean, responsive homepage
- User-friendly complaint form
- Professional UI with Bootstrap

✅ AI-Based Complaint Generation
- Template-based NLP
- Formal language conversion
- Structured letter format

✅ Department Suggestion
- Auto-routing based on complaint type
- Department contact information
- Jurisdiction mapping

✅ Download Feature
- PDF generation with ReportLab
- Text file export
- Proper file naming

✅ Database
- SQLite for data storage
- Complaint history tracking
- User records management

✅ Admin Panel
- Django admin interface
- Filtering and search
- Complaint management

✅ Authentication
- User registration
- Login system
- Dashboard for tracking

## Extra Features

✨ **Predefined Templates**
- Complaint templates for each type
- Easy customization

✨ **Multilingual Support**
- Base support for English, Hindi, Spanish
- Easy extension for more languages

✨ **Email Integration**
- Console backend for development
- SMTP configuration ready for production

✨ **Comprehensive Logging**
- Track all operations
- Error logging enabled

## Troubleshooting

### Database Issues
```bash
# Reset database
python manage.py flush
python manage.py migrate
```

### Static Files Issues
```bash
python manage.py collectstatic
```

### Port Already in Use
```bash
python manage.py runserver 8001
```

## Future Enhancements

- 🤖 Integration with advanced NLP APIs
- 📧 Automated email submission to departments
- 📱 Mobile app integration
- 🌍 Full multilingual support
- ⚖️ Legal document templates library
- 🔔 Email notifications and status updates
- 📊 Advanced analytics dashboard
- 🔐 Two-factor authentication

## Security Considerations

- User passwords are hashed using Django's default hasher
- CSRF protection enabled
- SQL injection prevention through Django ORM
- XSS protection through template escaping
- Sensitive data should be encrypted in production

## Performance Optimization

- Database indexing on frequently queried fields
- Template caching
- Static file compression
- Database query optimization

## Support & Contact

For issues, questions, or suggestions:
- Email: support@legalassistant.com
- Create an issue on the project repository

## License

This project is provided as-is for educational and legal assistance purposes.

## Disclaimer

This tool generates formal complaint letters based on user input. While the generated letters follow proper formal structure, users should review them carefully before submission. This is not a substitute for professional legal advice. For serious legal matters, consult with a qualified lawyer.

---

**Version**: 1.0.0  
**Last Updated**: 2026-04-29  
**Status**: Production Ready
