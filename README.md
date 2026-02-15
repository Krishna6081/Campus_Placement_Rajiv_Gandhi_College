# Campus Placement Portal

A comprehensive Django-based web application for managing campus placements. This portal enables students to apply for jobs/drives and allows admin/TPO to manage the entire placement process.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Creating Sample Data](#creating-sample-data)
- [Default Credentials](#default-credentials)
- [API Endpoints](#api-endpoints)
- [Database Models](#database-models)
- [Troubleshooting](#troubleshooting)

## Features

### For Students
- **User Registration & Authentication**
  - Easy signup with email verification
  - Secure login/logout
  - Manage profile (personal, academic, and document upload)

- **Job/Drive Browsing**
  - Browse all available job drives
  - Search and filter by company, location, and job type
  - View detailed job information
  - Check eligibility criteria

- **Job Applications**
  - Apply for jobs with eligibility checking
  - One application per job (no duplicates)
  - Track all applications with status updates
  - Withdraw applications if needed

- **Dashboard**
  - View all applications
  - Filter applications by status (Applied, Shortlisted, Selected, Rejected)
  - View interview details and feedback
  - Profile management

### For Admin/TPO
- **Authentication**
  - Secure admin login
  - Admin profile management

- **Job Management**
  - Create new job drives
  - Edit drive details
  - Delete drives
  - Track applications per drive
  - Set eligibility criteria and branches

- **Student Management**
  - View all students
  - Filter by branch and placement status
  - Edit student profiles
  - Mark students as placed

- **Application Management**
  - Review applications for each drive
  - Update application status (Applied → Shortlisted → Selected/Rejected)
  - Schedule interviews
  - Add feedback/notes
  - Track statistics

- **Dashboard Analytics**
  - Total students, drives, and applications
  - Placement rate and statistics
  - Application status distribution
  - Drive-wise performance metrics

## Project Structure

```
campus_placement/
├── campus_placement/        # Project settings
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL configuration
│   ├── wsgi.py             # WSGI configuration
│   └── asgi.py             # ASGI configuration
├── users/                  # User authentication & profiles
│   ├── models.py           # StudentProfile, AdminProfile
│   ├── views.py            # Authentication and profile views
│   ├── forms.py            # Registration and profile forms
│   ├── urls.py             # User URLs
│   └── admin.py            # Django admin configuration
├── jobs/                   # Job/Drive management
│   ├── models.py           # Drive model
│   ├── views.py            # Job listing and management views
│   ├── forms.py            # Drive creation and search forms
│   ├── urls.py             # Job URLs
│   └── admin.py            # Django admin configuration
├── applications/           # Job applications
│   ├── models.py           # Application model
│   ├── views.py            # Application views
│   ├── forms.py            # Application forms
│   ├── urls.py             # Application URLs
│   └── admin.py            # Django admin configuration
├── dashboard/              # Admin dashboard
│   ├── views.py            # Dashboard views
│   ├── urls.py             # Dashboard URLs
│   └── admin.py            # Dashboard admin config
├── templates/              # HTML templates
│   ├── base.html           # Base template with navigation
│   ├── home.html           # Home page
│   ├── users/              # User templates
│   ├── jobs/               # Job templates
│   ├── applications/       # Application templates
│   └── dashboard/          # Dashboard templates
├── static/                 # Static files
│   └── css/
│       └── style.css       # Custom styles
├── media/                  # User uploads (resumes)
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
├── seed_data.py           # Sample data script
└── README.md              # This file
```

## Requirements

- Python 3.8+
- Django 4.2
- SQLite3 (default database)
- pip (Python package manager)

## Installation

### 1. Clone or Download the Project

```bash
cd "Campus Placement"
```

### 2. Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file (Optional)

For production, create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
```

### 5. Run Migrations

Create the database tables:

```bash
python manage.py migrate
```

### 6. Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 7. Collect Static Files (for production)

```bash
python manage.py collectstatic
```

## Running the Application

### Start the Development Server

```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

### Access the Application

- **Home Page:** http://127.0.0.1:8000/
- **Student Signup:** http://127.0.0.1:8000/users/student-signup/
- **Admin Signup:** http://127.0.0.1:8000/users/admin-signup/
- **Login:** http://127.0.0.1:8000/users/login/
- **Jobs:** http://127.0.0.1:8000/jobs/
- **Dashboard:** http://127.0.0.1:8000/dashboard/ (Admin only)
- **Django Admin:** http://127.0.0.1:8000/admin/

## Creating Sample Data

Populate the database with sample students, drives, and applications:

### From Python Script

```bash
python seed_data.py
```

### Using Django Shell

```bash
python manage.py shell
```

Then in the shell:
```python
from seed_data import create_sample_data
create_sample_data()
```

The script creates:
- 1 admin user
- 5 sample students across different branches
- 4 sample job drives from major companies
- Sample applications linking students to drives

## Default Credentials

After running `seed_data.py`:

### Admin Account
- **Email:** admin@example.com
- **Password:** admin123
- **Role:** TPO (Training and Placement Officer)

### Student Accounts
- **Email:** raj.kumar@example.com
- **Password:** student123
- **Branch:** CS, CGPA: 8.5

- **Email:** priya.singh@example.com
- **Password:** student123
- **Branch:** IT, CGPA: 9.2

(Create more students as needed through signup)

## API Endpoints

### Authentication
- `POST /users/student-signup/` - Register as student
- `POST /users/admin-signup/` - Register as admin
- `POST /users/login/` - User login
- `GET /users/logout/` - User logout

### Jobs/Drives
- `GET /jobs/` - List all jobs
- `GET /jobs/<id>/` - Job details
- `POST /jobs/create/` - Create drive (admin only)
- `POST /jobs/<id>/edit/` - Edit drive (admin only)
- `POST /jobs/<id>/delete/` - Delete drive (admin only)

### Applications
- `POST /applications/apply/<drive_id>/` - Apply for a job (student)
- `GET /applications/my-applications/` - View student's applications
- `GET /applications/application/<id>/` - Application details
- `POST /applications/application/<id>/withdraw/` - Withdraw application
- `GET /applications/drive/<drive_id>/manage/` - Manage applications (admin)
- `POST /applications/application/<id>/update-status/` - Update status (admin)

### Profile
- `GET /users/profile/student/` - View student profile
- `POST /users/profile/student/update/` - Update student profile
- `GET /users/profile/admin/` - View admin profile

### Dashboard
- `GET /dashboard/` - Admin dashboard home
- `GET /dashboard/students/` - Manage students
- `GET /dashboard/drives/` - Manage drives
- `GET /dashboard/drive/<id>/statistics/` - Drive statistics

## Database Models

### StudentProfile
- User relationship (One-to-One)
- College name
- Branch (CS, IT, ECE, ME, CE, EE)
- Roll number
- CGPA (0-10)
- Resume upload
- Contact details
- Placement status

### AdminProfile
- User relationship (One-to-One)
- Department
- Designation
- Created timestamp

### Drive
- Company name
- Job title
- Description
- Salary range
- Location
- Minimum CGPA requirement
- Eligible branches (comma-separated)
- Drive date and application deadline
- Job type (Full-time/Internship)
- Admin who created it
- Status (Upcoming/Ongoing/Completed)

### Application
- Student reference (Foreign Key)
- Drive reference (Foreign Key)
- Application status
- Interview date and location (optional)
- Result notes
- Unique constraint (one application per student per drive)

## Key Features Implementation

### Role-Based Access Control
- **Students** can view jobs and apply
- **Admins/TPO** can manage drives and applications
- Protected views using `@login_required` and `@user_passes_test`

### Eligibility Checking
- Automatic eligibility verification based on CGPA and branch
- Visual indicators for student eligibility
- Option to view eligibility criteria

### Search & Filtering
- Search by company, job title, description
- Filter by location, job type, branch
- Filter applications by status

### File Upload
- Resume upload for students
- Secure file storage in media directory

### Bootstrap 5 UI
- Responsive design for all screen sizes
- Modern card-based layout
- Inline forms and modals
- Navigation bar with role-based links

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution:** Install requirements
```bash
pip install -r requirements.txt
```

### Issue: Database locked or migration errors
**Solution:** Delete `db.sqlite3` and run migrations again
```bash
rm db.sqlite3
python manage.py migrate
```

### Issue: Static files not loading
**Solution:** Collect static files
```bash
python manage.py collectstatic --clear --noinput
```

### Issue: Port 8000 already in use
**Solution:** Use a different port
```bash
python manage.py runserver 8001
```

### Issue: Can't login after signup
**Solution:** Check if user was created properly
```bash
python manage.py shell
from django.contrib.auth.models import User
User.objects.all()
```

## Future Enhancements

- Email notifications for application status changes
- Interview schedule calendar
- Analytics and reporting dashboard
- Resume parsing and skill extraction
- Job recommendations for students
- Mobile app
- Advanced reporting and export features
- User activity logging
- Email reminders for upcoming drives

## Security Considerations

- Uses Django's built-in CSRF protection
- Password hashing with Django's default hasher (PBKDF2)
- Session-based authentication
- SQL injection protection through ORM
- XSS protection in templates
- CORS headers configured for REST API (if added)

For production:
- Set `DEBUG = False` in settings
- Use strong `SECRET_KEY`
- Use database like PostgreSQL
- Enable HTTPS
- Configure allowed hosts (`ALLOWED_HOSTS`)
- Use environment variables for sensitive data

## Support & Contact

For issues or feature requests, please contact:
- Email: support@campusplacement.com
- Admin: admin@example.com

## License

This project is open source and available under the MIT License.

---

**Happy Platforming!** 🎓📊
