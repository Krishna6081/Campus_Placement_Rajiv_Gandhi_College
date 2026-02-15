#!/usr/bin/env python
"""Test script to check for template errors"""

import os
import sys
import django
from django.template import loader
from django.template.exceptions import TemplateDoesNotExist, TemplateSyntaxError

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_placement.settings')
django.setup()

# Test templates
templates_to_test = [
    'dashboard/dashboard_home.html',
    'dashboard/drive_statistics.html',
    'dashboard/manage_drives.html',
    'dashboard/manage_students.html',
]

print("=" * 60)
print("TESTING TEMPLATES FOR ERRORS")
print("=" * 60)

for template_name in templates_to_test:
    print(f"\nTesting: {template_name}")
    print("-" * 40)
    try:
        template = loader.get_template(template_name)
        print(f"✓ Template loaded successfully")
    except TemplateDoesNotExist as e:
        print(f"✗ Template not found: {e}")
    except TemplateSyntaxError as e:
        print(f"✗ Template syntax error: {e}")
        print(f"  Line {e.lineno}: {e.token}")
    except Exception as e:
        print(f"✗ Error: {e}")

print("\n" + "=" * 60)
print("Template testing complete!")
print("=" * 60)
