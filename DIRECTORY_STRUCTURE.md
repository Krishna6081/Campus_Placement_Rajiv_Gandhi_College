# Campus Placement Portal - Directory Structure

```
Campus Placement/
│
├── 📄 manage.py                          # Django management script
├── 📄 requirements.txt                   # Python dependencies
├── 📄 seed_data.py                       # Sample data generation script
├── 📄 .gitignore                         # Git ignore patterns
├── 📄 README.md                          # Full project documentation
├── 📄 QUICKSTART.md                      # Quick setup guide (5 minutes)
├── 📄 PROJECT_SUMMARY.md                 # This project overview
│
├── 📁 campus_placement/                  # Main Django project
│   ├── 📄 __init__.py
│   ├── 📄 settings.py                    # Django settings and configuration
│   ├── 📄 urls.py                        # Main URL configuration
│   ├── 📄 wsgi.py                        # WSGI application
│   └── 📄 asgi.py                        # ASGI application
│
├── 📁 users/                             # User authentication and profiles
│   ├── 📄 __init__.py
│   ├── 📄 models.py                      # StudentProfile, AdminProfile models
│   ├── 📄 views.py                       # Authentication views
│   ├── 📄 forms.py                       # Signup, login, profile forms
│   ├── 📄 urls.py                        # User URLs
│   ├── 📄 admin.py                       # Django admin configuration
│   ├── 📄 apps.py                        # App configuration
│   ├── 📄 signals.py                     # Django signals for auto-creation
│   └── 📁 migrations/                    # Database migrations
│
├── 📁 jobs/                              # Job/Drive management
│   ├── 📄 __init__.py
│   ├── 📄 models.py                      # Drive model
│   ├── 📄 views.py                       # Job listing and CRUD views
│   ├── 📄 forms.py                       # Drive creation and search forms
│   ├── 📄 urls.py                        # Job URLs
│   ├── 📄 admin.py                       # Django admin configuration
│   ├── 📄 apps.py                        # App configuration
│   └── 📁 migrations/                    # Database migrations
│
├── 📁 applications/                      # Job applications management
│   ├── 📄 __init__.py
│   ├── 📄 models.py                      # Application model
│   ├── 📄 views.py                       # Application CRUD views
│   ├── 📄 forms.py                       # Application and status forms
│   ├── 📄 urls.py                        # Application URLs
│   ├── 📄 admin.py                       # Django admin configuration
│   ├── 📄 apps.py                        # App configuration
│   └── 📁 migrations/                    # Database migrations
│
├── 📁 dashboard/                         # Admin/TPO dashboard
│   ├── 📄 __init__.py
│   ├── 📄 models.py                      # No custom models (uses other apps)
│   ├── 📄 views.py                       # Dashboard and management views
│   ├── 📄 urls.py                        # Dashboard URLs
│   ├── 📄 admin.py                       # Dashboard admin config
│   ├── 📄 apps.py                        # App configuration
│   └── 📁 migrations/                    # Database migrations (empty)
│
├── 📁 templates/                         # HTML templates
│   ├── 📄 base.html                      # Master template with navigation
│   ├── 📄 home.html                      # Home/landing page
│   │
│   ├── 📁 users/
│   │   ├── 📄 signup.html               # Student registration
│   │   ├── 📄 admin_signup.html         # Admin registration
│   │   ├── 📄 login.html                # Login page
│   │   ├── 📄 student_profile.html      # View student profile
│   │   ├── 📄 student_profile_update.html  # Edit student profile
│   │   └── 📄 admin_profile.html        # View admin profile
│   │
│   ├── 📁 jobs/
│   │   ├── 📄 job_list.html             # Browse jobs with search/filter
│   │   ├── 📄 job_detail.html           # Job details and apply button
│   │   ├── 📄 drive_form.html           # Create/edit drive form
│   │   └── 📄 drive_confirm_delete.html # Delete confirmation
│   │
│   ├── 📁 applications/
│   │   ├── 📄 my_applications.html      # Student's applications list
│   │   ├── 📄 application_detail.html   # Application details
│   │   ├── 📄 withdraw_confirmation.html # Withdrawal confirmation
│   │   ├── 📄 manage_applications.html  # Admin application management
│   │   └── 📄 update_application_status.html # Update status form
│   │
│   └── 📁 dashboard/
│       ├── 📄 dashboard_home.html       # Dashboard with stats
│       ├── 📄 manage_students.html      # Student list and filters
│       ├── 📄 manage_drives.html        # Drive management
│       └── 📄 drive_statistics.html     # Detailed drive analytics
│
├── 📁 static/                            # Static files (CSS, JS, images)
│   └── 📁 css/
│       └── 📄 style.css                 # Custom styling (Bootstrap overrides)
│
├── 📁 media/                             # User uploads
│   └── 📁 resumes/                      # Student resume uploads
│
└── 📁 db.sqlite3                         # SQLite database (created after first run)
```

## 📊 Project Statistics

- **Total Python Files:** 30+
- **Total Template Files:** 15+
- **Total Django Apps:** 4 (users, jobs, applications, dashboard)
- **Total Models:** 4 (StudentProfile, AdminProfile, Drive, Application)
- **Total Views:** 20+
- **Total Forms:** 8+
- **Total URLs:** 20+
- **Database Tables:** 10+ (including Django default tables)

## 🔑 Key File Descriptions

### Project Configuration
- **settings.py** - Core Django configuration (DEBUG, INSTALLED_APPS, DATABASES, etc.)
- **urls.py** - Main URL router for all apps
- **wsgi.py** - Production WSGI application
- **asgi.py** - WebSocket support (ASGI)

### Models (Database)
- **users/models.py** - StudentProfile, AdminProfile
- **jobs/models.py** - Drive (job postings)
- **applications/models.py** - Application (student applications)

### Views (Business Logic)
- **users/views.py** - Auth (signup, login, logout), profiles
- **jobs/views.py** - Job listing, search, CRUD
- **applications/views.py** - Apply, track, manage applications
- **dashboard/views.py** - Admin dashboard, statistics

### Forms (Input Validation)
- **users/forms.py** - SignUp, Login, Profile forms
- **jobs/forms.py** - DriveForm, SearchForm
- **applications/forms.py** - ApplicationForm, StatusForm

### URLs (Routing)
- **campus_placement/urls.py** - Main routes (/admin/, /users/, /jobs/, etc.)
- **users/urls.py** - User routes (/signup/, /login/, /profile/)
- **jobs/urls.py** - Job routes (/jobs/, /jobs/<id>/)
- **applications/urls.py** - App routes (/apply/, /my-applications/)
- **dashboard/urls.py** - Dashboard routes (/dashboard/, /statistics/)

### Templates (Frontend)
- **base.html** - Master layout with Bootstrap navbar
- **home.html** - Landing page
- **User templates** - Signup, login, profile management
- **Job templates** - Listings, details, management
- **Application templates** - Apply, track, manage
- **Dashboard templates** - Stats, analytics, management

### Static Files
- **style.css** - Custom CSS with Bootstrap 5 overrides, animations, responsive design

## 📈 Database Schema Overview

```
StudentProfile
├── user (OneToOne) → User
├── college
├── branch (CS, IT, ECE, ME, CE, EE)
├── roll_no (unique)
├── cgpa
├── resume (FileField)
├── phone
├── date_of_birth
├── address
└── placed (Boolean)

AdminProfile
├── user (OneToOne) → User
├── department
└── designation

Drive
├── company_name
├── job_title
├── description
├── salary
├── location
├── eligibility_cgpa
├── branches_eligible (comma-separated)
├── drive_date
├── application_deadline
├── job_type (full-time/internship)
├── status (upcoming/ongoing/completed)
└── created_by (ForeignKey) → User

Application
├── student (ForeignKey) → StudentProfile
├── drive (ForeignKey) → Drive
├── status (applied/shortlisted/selected/rejected)
├── interview_date
├── interview_location
├── result_notes
└── Unique Constraint: (student, drive)
```

## 🎯 App Responsibilities

**Users App:**
- User registration and authentication
- Student and admin profile management
- Role-based differentiation

**Jobs App:**
- Job drive (position) creation and management
- Eligibility criteria setup
- Job listing and search/filtering

**Applications App:**
- Student job applications
- Application status tracking
- Interview scheduling
- Admin feedback and notes

**Dashboard App:**
- Admin view of all data
- Statistics and analytics
- Student and drive management
- Application management

## 🔐 File Permissions & Security

- All views have proper authentication checks
- Admin-only views use `@user_passes_test` decorator
- Student-only views verify student profile
- Forms validate input to prevent injection
- CSRF protection enabled on all forms
- XSS protection through template escaping

## 📦 Dependencies

See `requirements.txt`:
- Django 4.2
- psycopg2-binary (PostgreSQL support)
- python-decouple (Environment variables)
- django-crispy-forms (Form rendering)
- crispy-bootstrap5 (Bootstrap form styling)
- Pillow (Image/file upload)
- django-extensions (Management commands)

## 🚀 Deployment Checklist

- [ ] Set DEBUG = False in settings.py
- [ ] Update SECRET_KEY
- [ ] Configure ALLOWED_HOSTS
- [ ] Use PostgreSQL for production database
- [ ] Enable HTTPS
- [ ] Run `python manage.py collectstatic`
- [ ] Configure email backend
- [ ] Set up environment variables
- [ ] Configure logging
- [ ] Set up database backups

---

**Complete! Ready to start development.** 🎉
