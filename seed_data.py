"""
Seed script to populate the database with sample data.
Run with: python manage.py seed_data
"""
import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_placement.settings')
django.setup()

from django.contrib.auth.models import User
from users.models import StudentProfile, AdminProfile
from jobs.models import Drive
from applications.models import Application

def create_sample_data():
    """Create sample data for testing"""
    
    print("Creating sample data...")
    
    # Create admin user
    if not User.objects.filter(username='admin@example.com').exists():
        admin_user = User.objects.create_user(
            username='admin@example.com',
            email='admin@example.com',
            password='admin123',
            first_name='Admin',
            last_name='User',
            is_staff=True,
            is_superuser=True
        )
        AdminProfile.objects.create(
            user=admin_user,
            department='Training and Placement',
            designation='TPO'
        )
        print("✓ Admin user created")
    
    # Create sample students
    students = []
    student_data = [
        {'email': 'raj.kumar@example.com', 'name': 'Raj Kumar', 'branch': 'CS', 'cgpa': 8.5, 'roll': 'CS001'},
        {'email': 'priya.singh@example.com', 'name': 'Priya Singh', 'branch': 'IT', 'cgpa': 9.2, 'roll': 'IT001'},
        {'email': 'amit.patel@example.com', 'name': 'Amit Patel', 'branch': 'CS', 'cgpa': 7.8, 'roll': 'CS002'},
        {'email': 'neha.gupta@example.com', 'name': 'Neha Gupta', 'branch': 'ECE', 'cgpa': 8.9, 'roll': 'ECE001'},
        {'email': 'rohit.verma@example.com', 'name': 'Rohit Verma', 'branch': 'ME', 'cgpa': 7.5, 'roll': 'ME001'},
    ]
    
    for data in student_data:
        if not User.objects.filter(username=data['email']).exists():
            user = User.objects.create_user(
                username=data['email'],
                email=data['email'],
                password='student123',
                first_name=data['name'].split()[0],
                last_name=data['name'].split()[1],
            )
            student = StudentProfile.objects.create(
                user=user,
                college='ABC Engineering College',
                branch=data['branch'],
                roll_no=data['roll'],
                cgpa=data['cgpa'],
                phone='9999999999',
            )
            students.append(student)
    print(f"✓ {len(students)} student users created")
    
    # Create sample job drives
    admin_user = User.objects.get(username='admin@example.com')
    drives = []
    
    drive_data = [
        {
            'company': 'Google India',
            'title': 'Software Engineer',
            'description': 'Google is looking for talented software engineers to join our team. We are seeking candidates with strong problem-solving skills and expertise in DSA.',
            'salary': '15-20 LPA',
            'location': 'Bangalore',
            'cgpa': 7.5,
            'branches': 'CS,IT',
            'job_type': 'full-time',
            'drive_date': datetime.now() + timedelta(days=15),
            'deadline': datetime.now() + timedelta(days=7),
        },
        {
            'company': 'Microsoft',
            'title': 'Cloud Engineer',
            'description': 'Microsoft is hiring Cloud Engineers with experience in Azure. Candidates should have knowledge of cloud architecture and deployment.',
            'salary': '12-18 LPA',
            'location': 'Hyderabad',
            'cgpa': 7.0,
            'branches': 'CS,IT,ECE',
            'job_type': 'full-time',
            'drive_date': datetime.now() + timedelta(days=20),
            'deadline': datetime.now() + timedelta(days=10),
        },
        {
            'company': 'Infosys',
            'title': 'Systems Engineer',
            'description': 'Infosys is recruiting for their Systems Engineer program. This is a great opportunity to work on various IT projects.',
            'salary': '8-12 LPA',
            'location': 'Pune',
            'cgpa': 6.5,
            'branches': 'CS,IT,ECE,ME',
            'job_type': 'full-time',
            'drive_date': datetime.now() + timedelta(days=10),
            'deadline': datetime.now() + timedelta(days=3),
        },
        {
            'company': 'TCS',
            'title': 'Summer Internship',
            'description': 'TCS is offering exciting summer internship opportunities for students. Perfect for gaining real-world experience.',
            'salary': '20,000-40,000',
            'location': 'Various',
            'cgpa': 6.0,
            'branches': 'CS,IT,ECE,ME,CE,EE',
            'job_type': 'internship',
            'drive_date': datetime.now() + timedelta(days=30),
            'deadline': datetime.now() + timedelta(days=20),
        },
    ]
    
    for data in drive_data:
        if not Drive.objects.filter(company_name=data['company'], job_title=data['title']).exists():
            drive = Drive.objects.create(
                company_name=data['company'],
                job_title=data['title'],
                description=data['description'],
                salary=data['salary'],
                location=data['location'],
                eligibility_cgpa=data['cgpa'],
                branches_eligible=data['branches'],
                job_type=data['job_type'],
                drive_date=data['drive_date'],
                application_deadline=data['deadline'],
                status='upcoming',
                created_by=admin_user,
            )
            drives.append(drive)
    print(f"✓ {len(drives)} job drives created")
    
    # Create sample applications
    if drives and students:
        applications_created = 0
        for drive in drives[:3]:  # First 3 drives
            for student in students[:3]:  # First 3 students
                if drive.is_eligible(student):
                    app, created = Application.objects.get_or_create(
                        student=student,
                        drive=drive,
                        defaults={'status': 'applied'}
                    )
                    if created:
                        applications_created += 1
        print(f"✓ {applications_created} applications created")
    
    print("\n✅ Sample data created successfully!")
    print("\nUser credentials:")
    print("Admin: admin@example.com / admin123")
    print("Student: raj.kumar@example.com / student123")
    print("         priya.singh@example.com / student123")

if __name__ == '__main__':
    create_sample_data()
