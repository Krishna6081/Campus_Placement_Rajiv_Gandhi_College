#!/usr/bin/env python
"""Test script to render templates with context and find runtime errors"""

import os
import sys
import django
from django.template import Template, Context, loader
from django.template.exceptions import TemplateDoesNotExist, TemplateSyntaxError
from django.utils import timezone

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_placement.settings')
django.setup()

from django.contrib.auth.models import User
from users.models import StudentProfile, AdminProfile
from jobs.models import Drive
from applications.models import Application

print("=" * 70)
print("RENDERING TEMPLATES WITH CONTEXT DATA")
print("=" * 70)

# Create test data
print("\nCreating test data...")
try:
    # Create test admin user
    admin_user = User.objects.create_user(
        username='admin@test.com',
        email='admin@test.com',
        password='test123',
        first_name='Admin',
        last_name='User',
        is_staff=True,
        is_superuser=True
    )
    AdminProfile.objects.create(user=admin_user, department='R&D')
    print("✓ Admin user created")
except Exception as e:
    admin_user = User.objects.filter(username='admin@test.com').first()
    if admin_user:
        print("✓ Admin user already exists")
    else:
        print(f"✗ Failed to create admin user: {e}")

    
# Create test drive
try:
    drive = Drive.objects.create(
        company_name='Test Company',
        job_title='Software Engineer',
        description='Test job',
        salary='5-7 LPA',
        location='Bangalore',
        eligibility_cgpa=6.0,
        branches_eligible='CS,IT,ECE',
        drive_date=timezone.now(),
        application_deadline=timezone.now(),
        job_type='full-time',
        created_by=admin_user,
        status='upcoming'
    )
    print(f"✓ Drive created: {drive.id}")
except Exception as e:
    drive = Drive.objects.first()
    if drive:
        print(f"✓ Drive already exists: {drive.id}")
    else:
        print(f"✗ Failed to create drive: {e}")

# Test dashboard_home.html
print("\nTesting: dashboard/dashboard_home.html")
print("-" * 70)
try:
    template = loader.get_template('dashboard/dashboard_home.html')
    context = {
        'total_students': 5,
        'total_drives': 2,
        'total_applications': 10,
        'placed_students': 2,
        'placement_rate': 40.0,
        'recent_drives': Drive.objects.all()[:5],
        'recent_applications': Application.objects.all()[:10],
        'application_status': {
            'applied': 5,
            'shortlisted': 3,
            'selected': 1,
            'rejected': 1,
        },
        'job_type_counts': {
            'full-time': 1,
            'internship': 1,
        },
        'user': admin_user,
    }
    rendered = template.render(context)
    print("✓ Template rendered successfully")
    # Check for common issues
    if '{{ ' in rendered:
        print("⚠ Warning: Found unrendered variables {{ }} in output")
    if '{% ' in rendered:
        print("⚠ Warning: Found unrendered tags {% %} in output")
except TemplateSyntaxError as e:
    print(f"✗ Template Syntax Error: {e}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test drive_statistics.html
print("\nTesting: dashboard/drive_statistics.html")
print("-" * 70)
try:
    template = loader.get_template('dashboard/drive_statistics.html')
    context = {
        'drive': drive,
        'total_applications': 10,
        'applied_count': 5,
        'shortlisted_count': 3,
        'selected_count': 1,
        'rejected_count': 1,
        'eligible_not_applied': 2,
        'applications': Application.objects.filter(drive=drive),
        'user': admin_user,
    }
    rendered = template.render(context)
    print("✓ Template rendered successfully")
    # Check for common issues
    if 'NaN' in rendered:
        print("⚠ Warning: Found NaN (division by zero?) in output")
    if '{{ ' in rendered:
        print("⚠ Warning: Found unrendered variables {{ }} in output")
    if '{% ' in rendered:
        print("⚠ Warning: Found unrendered tags {% %} in output")
except TemplateSyntaxError as e:
    print(f"✗ Template Syntax Error: {e}")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "=" * 70)
print("Template rendering test complete!")
print("=" * 70)
