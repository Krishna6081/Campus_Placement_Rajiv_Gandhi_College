# Campus Placement Portal - Command Reference Guide

## 🚀 Essential Commands

### Initial Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create database and tables
python manage.py migrate

# Create sample data
python seed_data.py
```

### Running the Application

```bash
# Start development server
python manage.py runserver

# Start on different port
python manage.py runserver 8001

# Run with debug output
python manage.py runserver --verbosity 3
```

---

## 🗄️ Database Commands

### Migrations

```bash
# Show migration status
python manage.py showmigrations

# Show pending migrations
python manage.py showmigrations | grep "\[ \]"

# Create new migrations for changes
python manage.py makemigrations

# Create migrations for specific app
python manage.py makemigrations users
python manage.py makemigrations jobs
python manage.py makemigrations applications
python manage.py makemigrations dashboard

# Apply migrations
python manage.py migrate

# Apply migrations for specific app
python manage.py migrate users
python manage.py migrate jobs

# Rollback to specific migration
python manage.py migrate users 0001

# Show migration details
python manage.py migrate --fake-initial
```

### Database Inspection

```bash
# Python shell for database queries
python manage.py shell

# Exit Python shell
exit()

# SQL inspection
python manage.py shell
from users.models import StudentProfile
StudentProfile.objects.all()
```

### Database Cleanup

```bash
# Delete database (start fresh)
# Windows:
del db.sqlite3
# macOS/Linux:
rm db.sqlite3

# Recreate everything
del db.sqlite3
python manage.py migrate
python seed_data.py
```

---

## 👥 User Management

### Creating Users

```bash
# Create superuser (admin)
python manage.py createsuperuser

# Create user via shell
python manage.py shell

from django.contrib.auth.models import User
User.objects.create_user(
    username='student@example.com',
    email='student@example.com',
    password='password123'
)

exit()
```

### User Queries

```bash
# View all users
python manage.py shell
from django.contrib.auth.models import User
print(User.objects.all())

# Get specific user
user = User.objects.get(email='admin@example.com')
print(user.first_name)

# Count users
User.objects.count()

# Filter users
User.objects.filter(is_staff=True)

exit()
```

---

## 📊 Data Management

### View Data

```bash
python manage.py shell

# View students
from users.models import StudentProfile
StudentProfile.objects.all()
StudentProfile.objects.filter(branch='CS')
StudentProfile.objects.filter(placed=True)

# View drives
from jobs.models import Drive
Drive.objects.all()
Drive.objects.filter(status='upcoming')

# View applications
from applications.models import Application
Application.objects.all()
Application.objects.filter(status='applied')

# Count data
print(f"Total students: {StudentProfile.objects.count()}")
print(f"Total drives: {Drive.objects.count()}")
print(f"Total applications: {Application.objects.count()}")

exit()
```

### Backup Data

```bash
# Export data
python manage.py dumpdata > backup.json

# Export specific app
python manage.py dumpdata users > users_backup.json

# Export specific model
python manage.py dumpdata users.StudentProfile > students.json

# Restore data
python manage.py loaddata backup.json
```

---

## 🔐 Admin Panel

### Django Admin Commands

```bash
# Access Django admin
# http://127.0.0.1:8000/admin/
# Login with superuser credentials

# Create tables for admin
python manage.py migrate

# Collect static files for admin
python manage.py collectstatic
```

---

## 🛠️ Development Commands

### Code Quality

```bash
# Check for syntax errors
python manage.py check

# Check specific app
python manage.py check users

# Find unused imports
python manage.py lint

# Run tests (if configured)
python manage.py test

# Test specific app
python manage.py test users
```

### Static Files

```bash
# Collect static files
python manage.py collectstatic

# Collect with cleanup
python manage.py collectstatic --clear --noinput

# Find missing static files
python manage.py findstatic style.css
```

### Extensions

```bash
# Show all available commands
python manage.py help

# Detailed command help
python manage.py help migrate
python manage.py help runserver
python manage.py help shell

# Show URLs
python manage.py show_urls
```

---

## 🔍 Debugging Commands

### Django Shell

```bash
# Interactive Python shell with Django context
python manage.py shell

# Import models
from django.contrib.auth.models import User
from users.models import StudentProfile
from jobs.models import Drive
from applications.models import Application

# Query examples
users = User.objects.all()
students = StudentProfile.objects.filter(branch='CS')
drives = Drive.objects.filter(status='upcoming')
applications = Application.objects.filter(status='applied')

# Test functions
student = students.first()
drive = drives.first()
print(drive.is_eligible(student))

# Update data
student.cgpa = 8.5
student.save()

# Delete data
student.delete()

exit()
```

### Logging

```bash
# Enable debug logging
# Add to settings.py:
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}

# View logs while running
python manage.py runserver --verbosity 3
```

---

## 📦 Dependency Management

### Pip Commands

```bash
# List all installed packages
pip list

# List installed packages with versions
pip freeze

# Install specific version
pip install Django==4.2

# Upgrade package
pip install --upgrade django-crispy-forms

# Install from requirements file
pip install -r requirements.txt

# Install requirements with updates
pip install -r requirements.txt --upgrade

# Uninstall package
pip uninstall django-extensions

# Show package info
pip show Django
```

### Virtual Environment

```bash
# Create new venv
python -m venv venv

# Activate venv (Windows)
venv\Scripts\activate

# Activate venv (macOS/Linux)
source venv/bin/activate

# Deactivate venv
deactivate

# List packages in venv
pip list

# Export requirements
pip freeze > requirements.txt
```

---

## 🧹 Cleanup Commands

### Clear Cache

```bash
# Remove Python cache files
# Windows:
for /d /r . %d in (__pycache__) do @if exist "%d" rd /s /q "%d"
for /r . %f in (*.pyc) do @del "%f"

# macOS/Linux:
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete
```

### Reset Database

```bash
# Complete reset
del db.sqlite3  # Windows: del, macOS/Linux: rm
python manage.py migrate
python seed_data.py

# Remove only user data (keep schema)
python manage.py flush

# Confirm deletion
# Type "yes" when prompted
```

### Clear Temporary Files

```bash
# Windows - Delete temp files
del *.pyc
rmdir __pycache__

# macOS/Linux - Delete temp files
rm -f *.pyc
rm -rf __pycache__
```

---

## 🚀 Deployment Commands

### Production Setup

```bash
# Collect static files
python manage.py collectstatic --clear --noinput

# Create fixtures for data migration
python manage.py dumpdata > initial_data.json

# Check settings
python manage.py check

# Run tests
python manage.py test

# Check for security issues
python manage.py check --deploy
```

### Environment Variables (Create .env)

```bash
# Create .env file
# Windows: type nul > .env
# macOS/Linux: touch .env

# Add to .env:
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:pass@localhost/dbname
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
```

---

## 📋 Quick Command Cheat Sheet

| Task | Command |
|:-----|:--------|
| Start Server | `python manage.py runserver` |
| Migration | `python manage.py migrate` |
| Create Data | `python seed_data.py` |
| Admin Panel | `python manage.py createsuperuser` |
| Django Shell | `python manage.py shell` |
| Collect Static | `python manage.py collectstatic` |
| Show URLs | `python manage.py show_urls` |
| Check Setup | `python manage.py check` |
| Database Backup | `python manage.py dumpdata > backup.json` |
| Flush Database | `python manage.py flush` |

---

## 🆘 Troubleshooting Commands

### Port Already in Use

```bash
# Check what's using port 8000
# Windows:
netstat -ano | findstr :8000

# Kill process using port
# Windows:
taskkill /PID <PID> /F

# macOS/Linux:
lsof -i :8000
kill -9 <PID>
```

### Verify Installation

```bash
# Check Python version
python --version

# Check Django version
django-admin --version
python -m django --version

# Check installed packages
pip list | grep -i django
pip show Django
```

### Environment Issues

```bash
# Check Python path
python -c "import sys; print(sys.executable)"

# Check Django settings module
echo %DJANGO_SETTINGS_MODULE%  # Windows
echo $DJANGO_SETTINGS_MODULE   # macOS/Linux

# Verify virtual environment active
# Windows: (venv) should appear in prompt
# macOS/Linux: (venv) should appear in prompt
```

---

## 📝 Logging & Monitoring

### View Server Logs

```bash
# Run with verbose output
python manage.py runserver --verbosity 3

# Check specific app
python manage.py check users

# Django debug mode
# Settings should have DEBUG=True
```

### Database Logs

```bash
# Enable query logging
python manage.py shell
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as context:
    User.objects.all()

print(f"Queries: {len(context)}")
for query in context:
    print(query['sql'])
```

---

## 📚 Learning Commands

### Django Documentation

```bash
# View command help
python manage.py help

# Detailed help for command
python manage.py help runserver
python manage.py help migrate

# Django shell exploration
python manage.py shell
from django.urls import reverse
from django.test import Client

# Test URL generation
reverse('jobs:job_list')
reverse('users:login')

# Test client for view testing
client = Client()
response = client.get('/')
print(response.status_code)

exit()
```

---

## 🔐 Security Commands

### Generate Secret Key

```bash
python manage.py shell

from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())

exit()
```

### Check Security

```bash
# Run security check
python manage.py check --deploy

# This checks:
# - ALLOWED_HOSTS
# - DEBUG setting
# - SECRET_KEY
# - Security middleware
# - HTTPS enforcement
```

---

## ⚡ Performance Commands

### Test Performance

```bash
# Django shell with timing
python manage.py shell

import time
from users.models import StudentProfile

start = time.time()
students = StudentProfile.objects.all()
list(students)  # Force evaluation
elapsed = time.time() - start

print(f"Time: {elapsed:.2f}s")
print(f"Count: {len(students)}")

exit()
```

---

**All Commands Ready!** 🚀

Use this guide as a reference while developing and deploying the Campus Placement Portal.
