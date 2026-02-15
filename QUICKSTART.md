# Campus Placement Portal - Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Migrations
```bash
python manage.py migrate
```

### Step 3: Create Sample Data (Optional but Recommended)
```bash
python seed_data.py
```

### Step 4: Start Development Server
```bash
python manage.py runserver
```

### Step 5: Open in Browser
Visit: **http://127.0.0.1:8000/**

---

## 🔐 Default Login Credentials

After running `seed_data.py`:

### Admin/TPO Login
- **Email:** admin@example.com
- **Password:** admin123
- **Access:** Admin Dashboard at http://127.0.0.1:8000/dashboard/

### Student Login (Example 1)
- **Email:** raj.kumar@example.com
- **Password:** student123
- **Branch:** Computer Science, CGPA: 8.5

### Student Login (Example 2)
- **Email:** priya.singh@example.com
- **Password:** student123
- **Branch:** Information Technology, CGPA: 9.2

---

## 📋 Key Features to Test

### For Students:
1. ✅ Signup with profile creation
2. ✅ Browse job listings and search
3. ✅ Check eligibility and apply for jobs
4. ✅ View and manage applications
5. ✅ Update profile and upload resume

### For Admin/TPO:
1. ✅ Create new job drives
2. ✅ Edit and delete drives
3. ✅ Manage student applications
4. ✅ Update application status
5. ✅ View dashboard with statistics

---

## 🛠️ Useful Commands

### Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### Access Django Admin Panel
- URL: http://127.0.0.1:8000/admin/
- Manage users, profiles, drives, and applications directly

### Run Python Shell
```bash
python manage.py shell
```

### Reset Database (Remove everything)
```bash
rm db.sqlite3  # Linux/Mac: rm db.sqlite3
del db.sqlite3  # Windows: del db.sqlite3
python manage.py migrate
```

### Collect Static Files (Production)
```bash
python manage.py collectstatic
```

---

## 📁 Project Structure

```
campus_placement/
├── users/              # Authentication & profiles
├── jobs/               # Job/drive listings
├── applications/       # Job applications
├── dashboard/          # Admin dashboard
├── templates/          # HTML templates
├── static/             # CSS/images
├── manage.py          # Django CLI
└── requirements.txt   # Dependencies
```

---

## 🔗 Important URLs

| Page | URL |
|:-----|:-----|
| Home | http://127.0.0.1:8000/ |
| Student Signup | http://127.0.0.1:8000/users/student-signup/ |
| Admin Signup | http://127.0.0.1:8000/users/admin-signup/ |
| Login | http://127.0.0.1:8000/users/login/ |
| Job Listings | http://127.0.0.1:8000/jobs/ |
| Admin Dashboard | http://127.0.0.1:8000/dashboard/ |
| Django Admin | http://127.0.0.1:8000/admin/ |

---

## 🚨 Troubleshooting

### Port 8000 already in use?
```bash
python manage.py runserver 8001
```

### Import errors after code changes?
```bash
# Stop server (Ctrl+C) and restart
python manage.py runserver
```

### Database issues?
```bash
python manage.py migrate --run-syncdb
```

### Need to restart fresh?
```bash
del db.sqlite3
python manage.py migrate
python seed_data.py
```

---

## 📚 Database Models Summary

- **StudentProfile**: Student info, CGPA, resume
- **AdminProfile**: Admin/TPO details
- **Drive**: Job postings with eligibility criteria
- **Application**: Student applications to drives

---

## ✨ Key Features

✅ **Authentication**
- Email-based student signup
- Admin/TPO registration
- Secure login/logout

✅ **Job Management**
- Create, edit, delete job drives
- Set eligibility (CGPA, branches)
- Track applications per drive

✅ **Applications**
- Students apply for jobs (one per job)
- Admin updates application status
- Track interview dates and feedback

✅ **Search & Filter**
- Search by company, job title
- Filter by location, job type, branch
- Filter applications by status

✅ **Responsive UI**
- Bootstrap 5 framework
- Mobile-friendly design
- Dark navigation bar
- Card-based layouts

---

## 📞 Next Steps

1. Explore the admin panel: http://127.0.0.1:8000/admin/
2. Create a student account and browse jobs
3. Login as admin and create a new drive
4. Have a student apply and manage the application
5. Customize the UI in `templates/` and `static/css/`

---

## 📖 For More Information

See **README.md** for:
- Detailed installation instructions
- Complete API documentation
- Database model descriptions
- Advanced configuration
- Deployment guidelines

---

**Ready to go!** 🚀

Any issues? Check the README.md or Django documentation: https://docs.djangoproject.com/
