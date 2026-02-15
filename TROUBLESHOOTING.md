# Campus Placement Portal - Troubleshooting Guide

## 🔧 Installation Issues

### Issue: `ModuleNotFoundError: No module named 'django'`

**Cause:** Django and dependencies not installed

**Solution:**
```bash
# Install all requirements
pip install -r requirements.txt

# Verify installation
python -m django --version
```

**Alternative - Fresh environment:**
```bash
# Create fresh virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

### Issue: `ModuleNotFoundError: No module named 'crispy_forms'`

**Cause:** Incomplete dependency installation

**Solution:**
```bash
# Install missing package
pip install django-crispy-forms crispy-bootstrap5

# Or reinstall all
pip install -r requirements.txt --force-reinstall
```

---

### Issue: SQLite3 not found

**Cause:** SQLite3 not installed (rare, usually comes with Python)

**Solution:**
```bash
# Windows
choco install sqlite

# macOS
brew install sqlite3

# Linux (Ubuntu/Debian)
sudo apt-get install sqlite3

# Or in WSL
wsl ~ sudo apt-get install sqlite3
```

---

## 🗄️ Database Issues

### Issue: `OperationalError: database disk image is malformed`

**Cause:** Corrupted database file

**Solution:**
```bash
# Delete corrupted database
rm db.sqlite3  # Linux/Mac
del db.sqlite3  # Windows

# Recreate database
python manage.py migrate

# Re-populate sample data
python seed_data.py
```

---

### Issue: `ProgrammingError: relation does not exist`

**Cause:** Database not migrated

**Solution:**
```bash
# Run all migrations
python manage.py migrate

# Check migration status
python manage.py showmigrations

# Run specific app migrations
python manage.py migrate users
python manage.py migrate jobs
python manage.py migrate applications
python manage.py migrate dashboard
```

---

### Issue: `IntegrityError: UNIQUE constraint failed`

**Cause:** Duplicate data when running seed_data.py multiple times

**Solution:**
```bash
# Option 1: Reset database
rm db.sqlite3
python manage.py migrate
python seed_data.py

# Option 2: Clear existing data and reseed
python manage.py shell
from django.contrib.auth.models import User
from users.models import StudentProfile, AdminProfile
from jobs.models import Drive
from applications.models import Application

User.objects.all().delete()
StudentProfile.objects.all().delete()
AdminProfile.objects.all().delete()
Drive.objects.all().delete()
Application.objects.all().delete()

exit()
python seed_data.py
```

---

## 🖥️ Server Issues

### Issue: `Address already in use` on port 8000

**Cause:** Another process using port 8000

**Solution:**
```bash
# Use different port
python manage.py runserver 8001

# Or kill process on Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Or kill process on Linux/Mac
lsof -i :8000
kill -9 <PID>
```

---

### Issue: Server not responding after code changes

**Cause:** Django cached bytecode

**Solution:**
```bash
# Stop server (Ctrl+C) and clear cache
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# Restart server
python manage.py runserver
```

---

### Issue: `CommandError: You must set the DJANGO_SETTINGS_MODULE`

**Cause:** Running Django commands from wrong directory

**Solution:**
```bash
# Make sure you're in project root directory
cd "Campus Placement"

# Set environment variable (optional)
export DJANGO_SETTINGS_MODULE=campus_placement.settings  # Linux/Mac
set DJANGO_SETTINGS_MODULE=campus_placement.settings     # Windows CMD
$env:DJANGO_SETTINGS_MODULE="campus_placement.settings"  # PowerShell

# Then run commands
python manage.py runserver
```

---

## 🔓 Authentication Issues

### Issue: Cannot login after signup

**Cause:** User not created properly or wrong email

**Solution:**
```bash
# Check if user exists
python manage.py shell
from django.contrib.auth.models import User
User.objects.all()  # Check all users

# Check StudentProfile
from users.models import StudentProfile
StudentProfile.objects.all()

# Create user manually if needed
user = User.objects.create_user(
    username='test@example.com',
    email='test@example.com',
    password='test123',
    first_name='Test',
    last_name='User'
)

# For students, also create profile
from users.models import StudentProfile
StudentProfile.objects.create(
    user=user,
    college='Test College',
    branch='CS',
    roll_no='CS001',
    cgpa=8.0
)

exit()
```

---

### Issue: "This user has no student profile" error

**Cause:** Student account created but profile not created

**Solution:**
```bash
# Create missing profile
python manage.py shell
from django.contrib.auth.models import User
from users.models import StudentProfile

user = User.objects.get(email='your-email@example.com')
StudentProfile.objects.create(
    user=user,
    college='Your College',
    branch='CS',
    roll_no='CS001',
    cgpa=8.5
)

exit()
```

---

### Issue: Admin cannot access admin dashboard

**Cause:** Missing AdminProfile

**Solution:**
```bash
# Create AdminProfile for user
python manage.py shell
from django.contrib.auth.models import User
from users.models import AdminProfile

user = User.objects.get(email='admin@example.com')
AdminProfile.objects.create(
    user=user,
    department='TPO',
    designation='Training Officer'
)

exit()
```

---

## 📁 File & Path Issues

### Issue: `FileNotFoundError: media/resumes/...`

**Cause:** Media directory not created

**Solution:**
```bash
# Create media directories
mkdir -p media/resumes

# On Windows
mkdir media\resumes
```

---

### Issue: Static files not loading (404 errors)

**Cause:** DEBUG=True missing or static files not collected

**Solution:**
```bash
# For development, ensure DEBUG=True in settings.py
# Then collect static files
python manage.py collectstatic --clear --noinput

# Verify CSS loads
# Visit: http://127.0.0.1:8000/static/css/style.css
```

---

### Issue: `TemplateDoesNotExist: base.html`

**Cause:** Templates directory not in TEMPLATES configuration

**Solution:**
```python
# Check settings.py TEMPLATES section:
TEMPLATES = [
    {
        'DIRS': [BASE_DIR / 'templates'],  # This line must exist
        'APP_DIRS': True,
        ...
    }
]

# Ensure templates/ folder exists
mkdir templates
```

---

## 🐛 Common View Errors

### Issue: `No StudentProfile matches given query`

**Cause:** Trying to access student profile when user is not a student

**Solution:**
```bash
# Check user type
python manage.py shell
from django.contrib.auth.models import User
user = User.objects.get(email='your-email@example.com')
print(hasattr(user, 'student_profile'))  # Should be True for students
print(hasattr(user, 'admin_profile'))    # Should be True for admins
exit()
```

---

### Issue: "Access denied. This page is for students only"

**Cause:** Admin trying to access student page

**Solution:**
- Admin cannot access student pages
- Log in with student account instead
- Or create a test student account

---

## 🔄 Data Issues

### Issue: Duplicated data in database

**Cause:** Running seed_data.py multiple times

**Solution:**
```bash
# Option 1: Delete entire database
rm db.sqlite3
python manage.py migrate
python seed_data.py

# Option 2: Clear specific data
python manage.py shell
from django.contrib.auth.models import User
from users.models import StudentProfile

# Delete all non-admin users
User.objects.filter(is_staff=False).delete()

exit()
```

---

### Issue: Strange data types or missing fields

**Cause:** Database schema doesn't match models

**Solution:**
```bash
# Check for unapplied migrations
python manage.py showmigrations | grep "\[ \]"

# Apply missing migrations
python manage.py migrate

# Or reset everything
rm db.sqlite3
python manage.py migrate
```

---

## 🌐 Browser Issues

### Issue: Page styling broken (no CSS)

**Cause:** Static files not served or wrong path

**Solution:**
```bash
# Ensure DEBUG=True in settings (development)
# Collect static files
python manage.py collectstatic --clear --noinput

# Check if CSS file exists
# Visit: http://127.0.0.1:8000/static/css/style.css

# If still broken, verify STATIC_URL in settings.py:
STATIC_URL = '/static/'
```

---

### Issue: Form not submitting or getting stuck

**Cause:** CSRF token missing or invalid

**Solution:**
```html
<!-- Ensure this is in all forms -->
{% csrf_token %}
```

Check form template has `{% csrf_token %}` tag

---

### Issue: Bootstrap styling not applied

**Cause:** Bootstrap CDN not loading or CSS conflict

**Solution:**
```bash
# Check base.html includes Bootstrap CDN
# Line should exist:
# <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">

# Clear browser cache (Ctrl+Shift+Delete)
# Hard refresh (Ctrl+F5)
```

---

## 🔍 Debugging Tips

### Enable Debug Mode
```python
# In settings.py
DEBUG = True
VERBOSE = True
```

### Check Logs
```bash
# View Django error logs
python manage.py runserver --verbosity 3

# Tail logs (Linux/Mac)
tail -f /var/log/django.log
```

### Django Shell for Testing
```bash
python manage.py shell

# Test models
from users.models import StudentProfile
from jobs.models import Drive
from applications.models import Application

# Query data
StudentProfile.objects.all()
Drive.objects.all()
Application.objects.all()

# Test functions
from django.contrib.auth.models import User
user = User.objects.first()
print(user.first_name)

exit()
```

### Check URL Routing
```bash
# View all URLs
python manage.py show_urls

# Test specific path
# Visit: http://127.0.0.1:8000/jobs/
```

---

## 📋 Verification Checklist

After setup, verify:
- [ ] Server runs without errors
- [ ] Home page loads
- [ ] Can signup as student
- [ ] Can signup as admin
- [ ] Can login with created account
- [ ] Student can view jobs
- [ ] Admin can create drives
- [ ] Student can apply for jobs
- [ ] Admin dashboard loads
- [ ] CSS/styling displays correctly
- [ ] Images load properly
- [ ] Forms submit successfully

---

## 🆘 Getting Help

### If issue persists:

1. **Check Django documentation:**
   - https://docs.djangoproject.com/

2. **Check project files:**
   - README.md - Full documentation
   - QUICKSTART.md - Quick setup
   - PROJECT_SUMMARY.md - Project overview

3. **Verify setup:**
   ```bash
   python --version          # Python 3.8+
   django-admin --version    # Django 4.2
   pip list                  # All packages installed
   ```

4. **Reset everything:**
   ```bash
   # Complete fresh start
   rm db.sqlite3
   pip install -r requirements.txt --force-reinstall
   python manage.py migrate
   python seed_data.py
   python manage.py runserver
   ```

---

**Still stuck?** Review the error message carefully and check the relevant section above! 🚀
