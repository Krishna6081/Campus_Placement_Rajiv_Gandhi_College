# College Information Module - Complete Documentation

## 📚 Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [Installation](#installation)
4. [Usage Guide](#usage-guide)
5. [Admin Panel](#admin-panel)
6. [Testing](#testing)
7. [Deployment](#deployment)
8. [Troubleshooting](#troubleshooting)

## Overview

The College Information Module is a comprehensive institutional website integrated into the Campus Placement Portal. It provides 9 distinct sections showcasing college information, programs, faculty, facilities, and more.

**Key Statistics:**
- 📄 9 Pages
- 🗄️ 7 Database Models
- 🧪 28 Unit Tests (100% pass rate)
- 🎨 Deep Blue Theme (#003366)
- 📱 Fully Responsive

## Features

### Public Pages
1. **Home** - Hero banner, statistics, quick links
2. **About** - History, vision, mission, leadership messages
3. **Programs** - BCA, BCS, M.Sc. CS details
4. **Admissions** - Procedures, eligibility, documents
5. **Faculty** - Teaching & non-teaching staff
6. **Facilities** - Campus infrastructure
7. **Gallery** - Photo gallery with lightbox
8. **Contact** - Form + Google Maps
9. **Feedback** - Rating system + testimonials

### Admin Features
- Content management for all sections
- Faculty/staff management
- Gallery image uploads
- Contact message viewing
- Feedback approval system

## Installation

The module is already installed and configured. No additional setup required.

**Verify Installation:**
```bash
python manage.py check
python manage.py test college
```

## Usage Guide

### For Students/Visitors

**Access College Module:**
1. Navigate to main portal
2. Click "College" dropdown in navbar
3. Select desired section

**Submit Feedback:**
1. Go to College > Feedback
2. Fill form (Name, Email, Rating 1-5, Message)
3. Submit - awaits admin approval

**Contact College:**
1. Go to College > Contact
2. Fill contact form
3. Message saved for staff review

### For Administrators

**Add Faculty Member:**
1. Login to `/admin/`
2. Navigate to College > Faculty
3. Click "Add Faculty"
4. Fill details:
   - Name, Qualification, Subject
   - Experience years
   - Upload photo (optional)
   - Email
5. Save

**Approve Feedback:**
1. Go to College > Feedbacks
2. Select feedbacks to approve
3. Actions > "Approve selected feedback"
4. Approved testimonials appear on feedback page

**Upload Gallery Images:**
1. College > Gallery Images
2. Add Gallery Image
3. Upload image, set title, category
4. Mark as active
5. Image appears in gallery with lightbox

**Manage Programs:**
1. College > Programs
2. Edit existing (BCA, BCS, M.Sc. CS)
3. Update duration, eligibility, overview, career opportunities

## Admin Panel

### Model Admin Features

| Model | Search | Filters | Actions |
|-------|--------|---------|---------|
| Program | name, full_name | active, name | - |
| Faculty | name, qualification, subject | active, subject | - |
| NonTeachingStaff | name, role, department | active, department, role | - |
| Facility | name, description | active | - |
| GalleryImage | title, description | active, category, date | - |
| ContactMessage | name, email, message | read, date | - |
| Feedback | name, email, message | approved, rating, date | Approve/Unapprove |

### Custom Admin Actions

**Feedback Approval:**
- Select feedbacks in admin
- Choose "Approve selected feedback" or "Unapprove selected feedback"
- Approved feedbacks display publicly

## Testing

### Run All Tests
```bash
# All college module tests (28 tests)
python manage.py test college --verbosity=2

# Unit tests only (17 tests)
python manage.py test college.tests

# Integration tests only (11 tests)
python manage.py test college.test_integration
```

### Test Coverage
- ✅ Model creation & validation (2 tests)
- ✅ All 9 views load correctly (9 tests)
- ✅ Form validation (6 tests)
- ✅ Integration with existing features (7 tests)
- ✅ Navigation flow (4 tests)

## Deployment

### Pre-Deployment Checklist

**Required:**
- [x] All migrations applied
- [x] Static files collected
- [x] Media directory configured
- [x] ALLOWED_HOSTS set
- [x] DEBUG = False (production)
- [x] SECRET_KEY secure

**Recommended:**
- [ ] Add actual faculty photos
- [ ] Upload gallery images
- [ ] Add Director/Principal photos
- [ ] Customize contact information
- [ ] Review all text content

### Deployment Commands
```bash
# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Populate sample data (optional)
python manage.py populate_college_data

# Create superuser (if needed)
python manage.py createsuperuser
```

### Production Settings

Update `settings.py`:
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECRET_KEY = '<secure-random-key>'

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

## Troubleshooting

### Common Issues

**Issue: College pages show 404**
- Solution: Ensure `college.urls` included in main `urls.py`
- Verify: `path('college/', include('college.urls', namespace='college'))`

**Issue: Static files not loading**
- Solution: Run `python manage.py collectstatic`
- Check: `STATIC_ROOT` and `STATIC_URL` in settings

**Issue: Forms not submitting**
- Solution: Check CSRF token in template: `{% csrf_token %}`
- Verify: Form method is POST

**Issue: Images not displaying**
- Solution: Configure `MEDIA_URL` and `MEDIA_ROOT`
- Add to `urlpatterns` in DEBUG mode:
  ```python
  if settings.DEBUG:
      urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
  ```

**Issue: Gallery lightbox not working**
- Solution: Ensure Bootstrap JS is loaded
- Check: Browser console for JavaScript errors

### Debug Mode

Enable verbose logging:
```python
# settings.py
LOGGING = {
    'version': 1,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'college': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

## File Structure

```
college/
├── __init__.py
├── admin.py              # Admin panel configuration
├── apps.py               
├── forms.py              # Contact & Feedback forms
├── models.py             # 7 models (Program, Faculty, etc.)
├── tests.py              # Unit tests (17 tests)
├── test_integration.py   # Integration tests (11 tests)
├── urls.py               # URL routing
├── views.py              # 9 view functions
├── management/
│   └── commands/
│       └── populate_college_data.py  # Sample data command
├── migrations/
│   └── 0001_initial.py
└── templates/
    └── college/
        ├── base_college.html
        ├── home.html
        ├── about.html
        ├── programs.html
        ├── admissions.html
        ├── faculty.html
        ├── facilities.html
        ├── gallery.html
        ├── contact.html
        └── feedback.html
```

## URLs

| URL Pattern | View | Purpose |
|-------------|------|---------|
| `/college/home/` | home | Landing page |
| `/college/about/` | about | College information |
| `/college/programs/` | programs | Academic programs |
| `/college/admissions/` | admissions | Admission info |
| `/college/faculty/` | faculty | Staff directory |
| `/college/facilities/` | facilities | Campus facilities |
| `/college/gallery/` | gallery | Photo gallery |
| `/college/contact/` | contact | Contact form |
| `/college/feedback/` | feedback_view | Feedback & testimonials |

## Model Relationships

```
Program (standalone)
  - name (CharField - BCA/BCS/MSC_CS)
  - full_name, duration, eligibility, overview, career_opportunities

Faculty (standalone)
  - name, qualification, subject, experience_years, photo, email

NonTeachingStaff (standalone)
  - name, role, department, photo

Facility (standalone)
  - name, description, image, icon_class, order

GalleryImage (standalone)
  - title, image, category, description

ContactMessage (standalone)
  - name, email, message, submitted_at, is_read

Feedback (standalone)
  - name, email, rating (1-5), message, is_approved
```

## Support

For issues or questions:
1. Check this documentation
2. Review test files for examples
3. Check Django logs
4. Verify database migrations

## Version Info

- Django: 4.x
- Bootstrap: 5.3.0
- Python: 3.x
- Database: SQLite (dev) / PostgreSQL (prod recommended)
