from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count
from users.models import StudentProfile, AdminProfile
from jobs.models import Drive
from applications.models import Application
from users.views import is_admin_user


def is_admin_or_tpo(user):
    """Check if user is admin/TPO"""
    return is_admin_user(user)


@login_required
@user_passes_test(is_admin_or_tpo)
def dashboard_home(request):
    """Admin dashboard home"""
    # Dashboard statistics
    total_students = StudentProfile.objects.count()
    total_drives = Drive.objects.count()
    total_applications = Application.objects.count()
    placed_students = StudentProfile.objects.filter(placed=True).count()
    
    # Recent drives with prefetched applications
    recent_drives = Drive.objects.prefetch_related('applications').order_by('-created_at')[:5]
    
    # Recent applications with related data (single query with select_related)
    recent_applications = Application.objects.select_related('student__user', 'drive').order_by('-created_at')[:10]
    
    # Status distribution (single aggregation query)
    status_counts = Application.objects.values('status').annotate(count=Count('id'))
    application_status = {'applied': 0, 'shortlisted': 0, 'selected': 0, 'rejected': 0}
    for row in status_counts:
        if row['status'] in application_status:
            application_status[row['status']] = row['count']
    
    job_type_counts = {
        'full-time': Drive.objects.filter(job_type='full-time').count(),
        'internship': Drive.objects.filter(job_type='internship').count(),
    }
    
    context = {
        'total_students': total_students,
        'total_drives': total_drives,
        'total_applications': total_applications,
        'placed_students': placed_students,
        'placement_rate': round((placed_students / total_students * 100), 2) if total_students > 0 else 0,
        'recent_drives': recent_drives,
        'recent_applications': recent_applications,
        'application_status': application_status,
        'job_type_counts': job_type_counts,
    }
    
    return render(request, 'dashboard/dashboard_home.html', context)


@login_required
@user_passes_test(is_admin_or_tpo)
def manage_students(request):
    """Manage all students"""
    students = StudentProfile.objects.prefetch_related('applications').select_related('user').all().order_by('user__first_name')
    
    # Filters
    branch_filter = request.GET.get('branch')
    placed_filter = request.GET.get('placed')
    
    if branch_filter:
        students = students.filter(branch=branch_filter)
    
    if placed_filter == 'true':
        students = students.filter(placed=True)
    elif placed_filter == 'false':
        students = students.filter(placed=False)
    
    context = {
        'students': students,
        'branches': StudentProfile.BRANCH_CHOICES,
        'current_branch': branch_filter,
        'current_placed': placed_filter,
    }
    
    return render(request, 'dashboard/manage_students.html', context)


@login_required
@user_passes_test(is_admin_or_tpo)
def manage_drives(request):
    """Manage all job drives"""
    drives = Drive.objects.prefetch_related('applications').order_by('-drive_date')
    
    # Filters
    status_filter = request.GET.get('status')
    company_filter = request.GET.get('company')
    
    if status_filter:
        drives = drives.filter(status=status_filter)
    
    if company_filter:
        drives = drives.filter(company_name__icontains=company_filter)
    
    context = {
        'drives': drives,
        'status_choices': Drive.STATUS_CHOICES,
        'current_status': status_filter,
        'current_company': company_filter,
    }
    
    return render(request, 'dashboard/manage_drives.html', context)


@login_required
@user_passes_test(is_admin_or_tpo)
def drive_statistics(request, pk):
    """View statistics for a specific drive"""
    from django.shortcuts import get_object_or_404
    
    drive = get_object_or_404(Drive, pk=pk)
    applications = Application.objects.filter(drive=drive).select_related('student__user')
    
    # Statistics
    total_applications = applications.count()
    applied_count = applications.filter(status='applied').count()
    shortlisted_count = applications.filter(status='shortlisted').count()
    selected_count = applications.filter(status='selected').count()
    rejected_count = applications.filter(status='rejected').count()
    
    # Eligible students who haven't applied
    eligible_students = []
    all_students = StudentProfile.objects.filter(placed=False)
    applied_student_ids = applications.values_list('student_id', flat=True)
    
    for student in all_students:
        if drive.is_eligible(student) and student.id not in applied_student_ids:
            eligible_students.append(student)
    
    context = {
        'drive': drive,
        'total_applications': total_applications,
        'applied_count': applied_count,
        'shortlisted_count': shortlisted_count,
        'selected_count': selected_count,
        'rejected_count': rejected_count,
        'eligible_not_applied': len(eligible_students),
        'applications': applications.select_related('student__user'),
    }
    
    return render(request, 'dashboard/drive_statistics.html', context)
