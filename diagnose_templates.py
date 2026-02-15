import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_placement.settings')
django.setup()

from django.conf import settings
from django.apps import apps
from django.template.utils import get_app_template_dirs

print("=" * 60)
print("DJANGO TEMPLATE DIAGNOSTIC")
print("=" * 60)

print("\n1. INSTALLED_APPS:")
for app in settings.INSTALLED_APPS:
    print(f"   - {app}")

print("\n2. APP TEMPLATE DIRECTORIES:")
template_dirs = get_app_template_dirs('templates')
for dir in template_dirs:
    print(f"   - {dir}")
    college_in_path = 'college' in str(dir).lower()
    print(f"     (Contains 'college': {college_in_path})")

print("\n3. COLLEGE APP CHECK:")
try:
    college_app = apps.get_app_config('college')
    print(f"   ✓ College app found")
    print(f"   - Name: {college_app.name}")
    print(f"   - Path: {college_app.path}")
    
    templates_path = os.path.join(college_app.path, 'templates')
    print(f"   - Templates path: {templates_path}")
    print(f"   - Exists: {os.path.exists(templates_path)}")
    
    if os.path.exists(templates_path):
        college_templates = os.path.join(templates_path, 'college')
        if os.path.exists(college_templates):
            files = os.listdir(college_templates)
            print(f"   - Files in templates/college: {len(files)}")
            for f in files:
                print(f"       • {f}")
except Exception as e:
    print(f"   ✗ Error: {e}")

print("\n4. TEMPLATE ENGINE SETTINGS:")
for template_config in settings.TEMPLATES:
    print(f"   - Backend: {template_config['BACKEND']}")
    print(f"   - DIRS: {template_config['DIRS']}")
    print(f"   - APP_DIRS: {template_config['APP_DIRS']}")

print("\n5. ATTEMPTING TEMPLATE LOAD:")
from django.template.loader import get_template
try:
    template = get_template('college/home.html')
    print("   ✓ SUCCESS: Template loaded!")
except Exception as e:
    print(f"   ✗ FAILED: {e}")

print("\n" + "=" * 60)
