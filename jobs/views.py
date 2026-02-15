from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.db.models import Q
from .models import Drive
from .forms import DriveForm, DriveSearchForm
from applications.models import Application
from users.views import is_admin_user, is_student


def is_admin_or_tpo(user):
    """Check if user is admin/TPO"""
    return is_admin_user(user)


@require_http_methods(["GET"])
def job_list(request):
    """View all available jobs/drives"""
    drives = Drive.objects.all().order_by('-drive_date')
    
    # Search and filter
    search_form = DriveSearchForm(request.GET)
    
    if request.GET:
        search_query = request.GET.get('search', '')
        branch_filter = request.GET.getlist('branch')
        location_filter = request.GET.get('location', '')
        job_type_filter = request.GET.get('job_type', '')
        
        if search_query:
            drives = drives.filter(
                Q(company_name__icontains=search_query) |
                Q(job_title__icontains=search_query) |
                Q(description__icontains=search_query)
            )
        
        if branch_filter:
            # Filter drives where at least one requested branch is eligible
            filtered_drives = []
            for drive in drives:
                eligible_branches = drive.get_eligible_branches()
                if any(branch in eligible_branches for branch in branch_filter):
                    filtered_drives.append(drive)
            drives = filtered_drives
        
        if location_filter:
            drives = [d for d in drives if location_filter.lower() in d.location.lower()]
        
        if job_type_filter:
            drives = [d for d in drives if d.job_type == job_type_filter]
    
    # Convert to list for pagination compatibility
    if not isinstance(drives, list):
        drives = list(drives)
    
    # Check eligibility and applications for logged-in students
    user_eligible_jobs = []
    user_applied_jobs = []
    
    if request.user.is_authenticated and is_student(request.user):
        student = request.user.student_profile
        user_applied = Application.objects.filter(student=student).values_list('drive_id', flat=True)
        
        for drive in drives:
            is_eligible = drive.is_eligible(student)
            has_applied = drive.id in user_applied
            
            if is_eligible:
                user_eligible_jobs.append(drive.id)
            if has_applied:
                user_applied_jobs.append(drive.id)
    
    context = {
        'drives': drives,
        'search_form': search_form,
        'user_eligible_jobs': user_eligible_jobs,
        'user_applied_jobs': user_applied_jobs,
    }
    
    return render(request, 'jobs/job_list.html', context)


@require_http_methods(["GET"])
def job_detail(request, pk):
    """View job details"""
    drive = get_object_or_404(Drive, pk=pk)
    
    # Check if user applied
    has_applied = False
    is_eligible = False
    
    if request.user.is_authenticated and is_student(request.user):
        student = request.user.student_profile
        is_eligible = drive.is_eligible(student)
        has_applied = Application.objects.filter(drive=drive, student=student).exists()
    
    context = {
        'drive': drive,
        'is_eligible': is_eligible,
        'has_applied': has_applied,
    }
    
    return render(request, 'jobs/job_detail.html', context)


@login_required
@user_passes_test(is_admin_or_tpo)
def create_drive(request):
    """Create a new job drive (Admin/TPO only)"""
    if request.method == 'POST':
        form = DriveForm(request.POST)
        if form.is_valid():
            drive = form.save(commit=False)
            drive.created_by = request.user
            drive.save()
            messages.success(request, f'Drive for {drive.company_name} created successfully!')
            return redirect('dashboard:home')
    else:
        form = DriveForm()
    
    context = {'form': form, 'title': 'Create Job Drive'}
    return render(request, 'jobs/drive_form.html', context)


@login_required
@user_passes_test(is_admin_or_tpo)
def edit_drive(request, pk):
    """Edit a job drive (Admin/TPO only)"""
    drive = get_object_or_404(Drive, pk=pk)
    
    if request.method == 'POST':
        form = DriveForm(request.POST, instance=drive)
        if form.is_valid():
            drive = form.save()
            messages.success(request, f'Drive for {drive.company_name} updated successfully!')
            return redirect('dashboard:home')
    else:
        form = DriveForm(instance=drive)
    
    context = {'form': form, 'title': 'Edit Job Drive', 'drive': drive}
    return render(request, 'jobs/drive_form.html', context)


@login_required
@user_passes_test(is_admin_or_tpo)
def delete_drive(request, pk):
    """Delete a job drive (Admin/TPO only)"""
    drive = get_object_or_404(Drive, pk=pk)
    company_name = drive.company_name
    
    if request.method == 'POST':
        drive.delete()
        messages.success(request, f'Drive for {company_name} deleted successfully!')
        return redirect('dashboard:home')
    
    context = {'drive': drive}
    return render(request, 'jobs/drive_confirm_delete.html', context)
