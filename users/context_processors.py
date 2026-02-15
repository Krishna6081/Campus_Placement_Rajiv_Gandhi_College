"""
Context processors for safe user role checks in templates.
Avoids RelatedObjectDoesNotExist when accessing user.student_profile or user.admin_profile
for users who don't have those profiles (e.g. staff/superuser).
"""
from .models import StudentProfile, AdminProfile


def user_roles(request):
    """Add user_is_student and user_is_admin to template context."""
    context = {}
    if request.user.is_authenticated:
        context['user_is_student'] = _has_student_profile(request.user)
        context['user_is_admin'] = _has_admin_profile(request.user)
    else:
        context['user_is_student'] = False
        context['user_is_admin'] = False
    return context


def _has_student_profile(user):
    """Safely check if user has a StudentProfile without raising."""
    try:
        user.student_profile
        return True
    except StudentProfile.DoesNotExist:
        return False


def _has_admin_profile(user):
    """Safely check if user has an AdminProfile without raising."""
    try:
        user.admin_profile
        return True
    except AdminProfile.DoesNotExist:
        return False
