from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.db import IntegrityError
from jobs.models import Drive
from .models import Application
from .forms import ApplicationForm, ApplicationStatusForm
from users.views import is_student, is_admin_user


def is_admin_or_tpo(user):
    """Check if user is admin/TPO"""
    return is_admin_user(user)


@login_required
@user_passes_test(is_student)
@require_http_methods(["POST"])
def apply_for_job(request, pk):
    """Student applies for a job"""
    from django.utils import timezone
    
    drive = get_object_or_404(Drive, pk=pk)
    student = request.user.student_profile
    
    # Email verification check removed - allow all users to apply
    
    # Check deadline
    if timezone.now() > drive.application_deadline:
        messages.error(request, 'Application deadline has passed. You cannot apply for this job.')
        return redirect('jobs:job_detail', pk=drive.pk)
    
    # Check eligibility
    if not drive.is_eligible(student):
        messages.error(request, 'You are not eligible for this drive.')
        return redirect('jobs:job_detail', pk=drive.pk)
    
    # Try to create application
    try:
        application, created = Application.objects.get_or_create(student=student, drive=drive)
        if created:
            messages.success(request, f'Successfully applied for {drive.company_name}!')
        else:
            messages.info(request, f'You have already applied for {drive.company_name}.')
    except IntegrityError:
        messages.error(request, 'You have already applied for this job.')
    
    return redirect('jobs:job_detail', pk=drive.pk)


@login_required
@user_passes_test(is_student)
def my_applications(request):
    """View student's applications"""
    student = request.user.student_profile
    applications = Application.objects.filter(student=student).select_related('drive')
    
    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter and status_filter in dict(Application.STATUS_CHOICES):
        applications = applications.filter(status=status_filter)
    
    context = {
        'applications': applications,
        'status_choices': Application.STATUS_CHOICES,
        'current_status': status_filter,
    }
    
    return render(request, 'applications/my_applications.html', context)


@login_required
@user_passes_test(is_student)
def application_detail(request, pk):
    """View application details"""
    application = get_object_or_404(Application, pk=pk)
    
    # Check if this is the student's own application
    if application.student.user != request.user:
        messages.error(request, 'You do not have permission to view this application.')
        return redirect('applications:my_applications')
    
    context = {'application': application}
    return render(request, 'applications/application_detail.html', context)


@login_required
@user_passes_test(is_student)
def withdraw_application(request, pk):
    """Withdraw application (delete)"""
    application = get_object_or_404(Application, pk=pk)
    
    # Check if this is the student's own application
    if application.student.user != request.user:
        messages.error(request, 'You do not have permission to withdraw this application.')
        return redirect('applications:my_applications')
    
    if request.method == 'POST':
        company_name = application.drive.company_name
        application.delete()
        messages.success(request, f'Application for {company_name} withdrawn successfully.')
        return redirect('applications:my_applications')
    
    context = {'application': application}
    return render(request, 'applications/withdraw_confirmation.html', context)


@login_required
@user_passes_test(is_admin_or_tpo)
def manage_applications(request, drive_id):
    """Admin view all applications for a drive"""
    drive = get_object_or_404(Drive, pk=drive_id)
    applications = Application.objects.filter(drive=drive).select_related('student__user')
    
    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter and status_filter in dict(Application.STATUS_CHOICES):
        applications = applications.filter(status=status_filter)
    
    context = {
        'drive': drive,
        'applications': applications,
        'status_choices': Application.STATUS_CHOICES,
        'current_status': status_filter,
        'total_applications': drive.applications.count(),
        'shortlisted_count': drive.applications.filter(status='shortlisted').count(),
        'selected_count': drive.applications.filter(status='selected').count(),
        'rejected_count': drive.applications.filter(status='rejected').count(),
    }
    
    return render(request, 'applications/manage_applications.html', context)


@login_required
@user_passes_test(is_admin_or_tpo)
def update_application_status(request, pk):
    """Admin update application status"""
    application = get_object_or_404(Application, pk=pk)
    
    if request.method == 'POST':
        form = ApplicationStatusForm(request.POST, instance=application)
        if form.is_valid():
            old_status = application.status
            form.save()
            application.refresh_from_db()
            messages.success(request, f'Application status updated from {old_status} to {application.status}.')
            return redirect('applications:manage_applications', drive_id=application.drive.pk)
    else:
        form = ApplicationStatusForm(instance=application)
    
    context = {
        'form': form,
        'application': application,
        'title': f'Update Application - {application.student.user.get_full_name()}'
    }
    
    return render(request, 'applications/update_application_status.html', context)
