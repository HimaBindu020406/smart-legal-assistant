# Quick Start Guide - Smart Legal Assistant

## 🚀 Quick Start (5 minutes)

### For Windows Users:
1. Navigate to the project directory in Command Prompt
2. Run: `setup.bat`
3. Follow the prompts
4. Open browser to: `http://127.0.0.1:8000`

### For Mac/Linux Users:
1. Navigate to the project directory in Terminal
2. Run: `bash setup.sh`
3. Follow the prompts
4. Open browser to: `http://127.0.0.1:8000`

---

## 📋 Manual Setup (If scripts don't work)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Create Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Admin Account
```bash
python manage.py createsuperuser
```
- Enter desired username
- Enter email
- Enter password (won't show while typing)
- Confirm password

### Step 4: Initialize Complaint Types
```bash
python setup.py
```

### Step 5: Run Server
```bash
python manage.py runserver
```

---

## 🌐 Access the Application

- **Homepage**: http://127.0.0.1:8000
- **Admin Panel**: http://127.0.0.1:8000/admin
- **Create Complaint**: http://127.0.0.1:8000/create
- **Dashboard**: http://127.0.0.1:8000/dashboard (after login)

---

## 👤 Default Accounts

After setup, you can use:
- **Admin**: Superuser account you created during setup
- **Regular User**: Create via registration page

---

## 🛠️ Common Commands

```bash
# Run development server
python manage.py runserver

# Run on specific port
python manage.py runserver 8001

# Create new superuser
python manage.py createsuperuser

# Show SQL migrations
python manage.py sqlmigrate complaints 0001

# Run tests
python manage.py test

# Django shell
python manage.py shell

# Collect static files (for production)
python manage.py collectstatic
```

---

## 🎨 Test the Application

1. **Create a Complaint**
   - Click "New Complaint"
   - Fill form with test data
   - Click "Generate"

2. **Download Complaint**
   - Download as PDF or TXT
   - Check the generated formal letter

3. **View Admin Panel**
   - Go to /admin/
   - Login with superuser
   - View created complaints

---

## 📱 Features to Try

✅ Create complaint without registration
✅ Register and login
✅ View complaint history in dashboard
✅ Generate formal complaint letter
✅ Download as PDF and TXT
✅ View department suggestions
✅ Admin panel management

---

## 🐛 Troubleshooting

### Port 8000 already in use?
```bash
python manage.py runserver 8001
```

### Database errors?
```bash
python manage.py flush
python manage.py migrate
```

### Static files not loading?
```bash
python manage.py collectstatic --noinput
```

### Permission denied (Linux/Mac)?
```bash
chmod +x setup.sh
bash setup.sh
```

---

## 📞 Need Help?

1. Check README.md for detailed documentation
2. Review the Django docs: https://docs.djangoproject.com/
3. Check ReportLab docs for PDF issues: https://www.reportlab.com/

---

**Enjoy using Smart Legal Assistant!** 🎉
