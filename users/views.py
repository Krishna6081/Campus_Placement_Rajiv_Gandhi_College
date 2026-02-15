from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.db import transaction
from .forms import StudentSignUpForm, StudentProfileForm, AdminSignUpForm, AdminProfileForm, StudentProfileUpdateForm
from .models import StudentProfile, AdminProfile
from django.contrib.auth.models import User


def is_student(user):
    """Check if user has a student profile"""
    return hasattr(user, 'student_profile')


def is_admin_user(user):
    """Check if user has an admin profile"""
    return hasattr(user, 'admin_profile')


@require_http_methods(["GET", "POST"])
def student_signup(request):
    if request.method == 'POST':
        form = StudentSignUpForm(request.POST)
        profile_form = StudentProfileForm(request.POST, request.FILES)
        
        if form.is_valid() and profile_form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save()
                    profile = profile_form.save(commit=False)
                    profile.user = user
                    # Save mobile number from signup form
                    profile.mobile_number = form.cleaned_data.get('mobile_number', '')
                    # Set verification flags to True by default (no verification required)
                    profile.is_email_verified = True
                    profile.is_mobile_verified = False
                    profile.save()  # saves resume to MEDIA_ROOT/resumes/ via FileField
                    
                    messages.success(request, 'Account created successfully! You can now log in.')
                    return redirect('users:login')
            except Exception as e:
                messages.error(request, f'Registration failed. Please try again. ({e})')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
            for field, errors in profile_form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = StudentSignUpForm()
        profile_form = StudentProfileForm()
    
    context = {'form': form, 'profile_form': profile_form, 'title': 'Student Signup'}
    return render(request, 'users/signup.html', context)


@require_http_methods(["GET", "POST"])
def admin_signup(request):
    if request.method == 'POST':
        form = AdminSignUpForm(request.POST)
        admin_form = AdminProfileForm(request.POST)
        
        if form.is_valid() and admin_form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save(commit=False)
                    # IMPORTANT: Grant Django admin access
                    user.is_staff = True
                    user.is_superuser = True
                    user.save()
                    
                    # Signal may have already created AdminProfile (ensure_user_profile). Use get_or_create to avoid IntegrityError.
                    admin_profile, _ = AdminProfile.objects.get_or_create(
                        user=user,
                        defaults={
                            'department': admin_form.cleaned_data.get('department', ''),
                            'designation': admin_form.cleaned_data.get('designation', ''),
                        }
                    )
                    if not _:
                        admin_profile.department = admin_form.cleaned_data.get('department', '')
                        admin_profile.designation = admin_form.cleaned_data.get('designation', '')
                        admin_profile.save()
                messages.success(request, 'Admin account created successfully! You can now access the Django admin panel.')
                return redirect('users:login')
            except Exception as e:
                messages.error(request, f'Registration failed. Please try again. ({e})')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
            for field, errors in admin_form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = AdminSignUpForm()
        admin_form = AdminProfileForm()
    
    context = {'form': form, 'admin_form': admin_form, 'title': 'Admin Signup'}
    return render(request, 'users/admin_signup.html', context)


@require_http_methods(["GET", "POST"])
def student_login(request):
    """Student-specific login"""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            user = User.objects.get(email=email)
            
            # Check if user is a student
            if not hasattr(user, 'student_profile'):
                messages.error(request, 'This account is not registered as a student. Please use the admin login.')
                return render(request, 'users/student_login.html', {'title': 'Student Login'})
            
            user = authenticate(request, username=user.username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid email or password.')
        except User.DoesNotExist:
            messages.error(request, 'Student account not found. Please check your email or sign up.')
    
    return render(request, 'users/student_login.html', {'title': 'Student Login'})


@require_http_methods(["GET", "POST"])
def admin_login(request):
    """Admin-specific login"""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            user = User.objects.get(email=email)
            
            # Check if user is an admin
            if not hasattr(user, 'admin_profile'):
                messages.error(request, 'This account is not registered as an admin. Please use the student login.')
                return render(request, 'users/admin_login.html', {'title': 'Admin Login'})
            
            user = authenticate(request, username=user.username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                return redirect('dashboard:home')
            else:
                messages.error(request, 'Invalid email or password.')
        except User.DoesNotExist:
            messages.error(request, 'Admin account not found. Please check your email or sign up.')
    
    return render(request, 'users/admin_login.html', {'title': 'Admin Login'})


@require_http_methods(["GET", "POST"])
def login_view(request):
    """Legacy unified login - redirects to student login"""
    return redirect('users:student_login')


@require_http_methods(["GET"])
@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('home')


@login_required
def student_profile(request):
    """View student profile"""
    if not is_student(request.user):
        messages.error(request, 'Access denied. This page is for students only.')
        return redirect('home')
    
    # Use get_or_create to safely handle missing profiles
    try:
        student = request.user.student_profile
    except StudentProfile.DoesNotExist:
        messages.error(request, 'Profile not found. Please complete your registration.')
        return redirect('users:login')
    
    context = {'student': student}
    return render(request, 'users/student_profile.html', context)


@login_required
def student_info(request):
    """Display comprehensive student information"""
    if not is_student(request.user):
        messages.error(request, 'Access denied. This page is for students only.')
        return redirect('home')
    
    try:
        student = request.user.student_profile
    except StudentProfile.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('users:login')
    
    # Process skills into a list
    skills_list = []
    if student.skills:
        skills_list = [skill.strip() for skill in student.skills.split(',')]
    
    context = {
        'student': student,
        'skills_list': skills_list
    }
    return render(request, 'users/student_info.html', context)


@login_required
def student_info_update(request):
    """Update student's educational background, skills, and experience"""
    if not is_student(request.user):
        messages.error(request, 'Access denied. This page is for students only.')
        return redirect('home')
    
    try:
        student = request.user.student_profile
    except StudentProfile.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('users:login')
    
    if request.method == 'POST':
        # Manual form processing for specific fields
        student.percentage_10th = request.POST.get('percentage_10th') or None
        student.percentage_12th = request.POST.get('percentage_12th') or None
        student.year_of_passing = request.POST.get('year_of_passing') or None
        student.skills = request.POST.get('skills', '')
        student.certifications = request.POST.get('certifications', '')
        student.internship_experience = request.POST.get('internship_experience', '')
        student.hobbies = request.POST.get('hobbies', '')
        
        student.save()
        messages.success(request, 'Your information has been updated successfully!')
        return redirect('users:student_info')
    
    context = {'student': student}
    return render(request, 'users/student_info_update.html', context)



@login_required
def student_profile_update(request):
    """Update student profile"""
    if not is_student(request.user):
        messages.error(request, 'Access denied. This page is for students only.')
        return redirect('home')
    
    student = request.user.student_profile
    
    if request.method == 'POST':
        form = StudentProfileUpdateForm(request.POST, request.FILES, instance=student, user=request.user)
        if form.is_valid():
            profile = form.save(commit=False)
            
            # Update user data
            request.user.first_name = form.cleaned_data['first_name']
            request.user.last_name = form.cleaned_data['last_name']
            request.user.email = form.cleaned_data['email']
            request.user.save()
            
            profile.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('users:student_profile')
    else:
        form = StudentProfileUpdateForm(instance=student, user=request.user)
    
    context = {'form': form, 'student': student}
    return render(request, 'users/student_profile_update.html', context)


@login_required
def admin_profile(request):
    """View admin profile"""
    if not is_admin_user(request.user):
        messages.error(request, 'Access denied. This page is for admins only.')
        return redirect('home')
    
    # Safely handle missing admin profile
    try:
        admin = request.user.admin_profile
    except AdminProfile.DoesNotExist:
        messages.error(request, 'Admin profile not found. Please contact support.')
        return redirect('home')
    
    context = {'admin': admin}
    return render(request, 'users/admin_profile.html', context)



# Email Verification Views
def email_verification_pending(request):
    """Show page asking user to verify email"""
    return render(request, 'users/email_verification_pending.html', {'title': 'Verify Your Email'})


def verify_email(request, uidb64, token):
    """Verify email with token"""
    from django.contrib.auth.tokens import default_token_generator
    from django.utils.http import urlsafe_base64_decode
    from django.utils.encoding import force_str
    
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None
    
    if user is not None and default_token_generator.check_token(user, token):
        if hasattr(user, 'student_profile'):
            user.student_profile.is_email_verified = True
            user.student_profile.save()
            messages.success(request, 'Email verified successfully! You can now log in.')
            return redirect('users:login')
    
    messages.error(request, 'Invalid or expired verification link.')
    return redirect('users:email_verification_pending')


# OTP Verification Views
@login_required
def request_otp(request):
    """Request OTP for mobile verification"""
    from .models import OTP
    from .forms import OTPVerificationForm
    import random
    
    if not is_student(request.user):
        messages.error(request, 'Access denied.')
        return redirect('home')
    
    student = request.user.student_profile
    
    if request.method == 'POST':
        mobile_number = request.POST.get('mobile_number', '').strip()
        
        if not mobile_number:
            messages.error(request, 'Please enter a mobile number.')
        elif len(mobile_number) != 10 or not mobile_number.isdigit():
            messages.error(request, 'Please enter a valid 10-digit mobile number.')
        else:
            # Generate 6-digit OTP
            otp_code = str(random.randint(100000, 999999))
            
            # Store OTP
            OTP.objects.create(mobile_number=mobile_number, otp_code=otp_code)
            
            # Save mobile number
            student.mobile_number = mobile_number
            student.save()
            
            # Simulate sending SMS (print to console)
            print(f"[OTP SIMULATION] Mobile: {mobile_number}, OTP: {otp_code}")
            messages.success(request, f'OTP sent to {mobile_number}! (Check console for simulation)')
            
            # Store mobile in session for verification
            request.session['verify_mobile'] = mobile_number
            return redirect('users:verify_otp')
    
    context = {
        'title': 'Mobile Verification',
        'current_mobile': student.mobile_number
    }
    return render(request, 'users/request_otp.html', context)


@login_required
def verify_otp(request):
    """Verify OTP code"""
    from .models import OTP
    from .forms import OTPVerificationForm
    from django.utils import timezone
    from datetime import timedelta
    
    if not is_student(request.user):
        messages.error(request, 'Access denied.')
        return redirect('home')
    
    student = request.user.student_profile
    mobile_number = request.session.get('verify_mobile')
    
    if not mobile_number:
        messages.error(request, 'Please request OTP first.')
        return redirect('users:request_otp')
    
    if request.method == 'POST':
        form = OTPVerificationForm(request.POST)
        if form.is_valid():
            otp_code = form.cleaned_data['otp_code']
            
            # Check OTP validity (within 10 minutes)
            ten_minutes_ago = timezone.now() - timedelta(minutes=10)
            otp_record = OTP.objects.filter(
                mobile_number=mobile_number,
                otp_code=otp_code,
                created_at__gte=ten_minutes_ago,
                is_verified=False
            ).first()
            
            if otp_record:
                otp_record.is_verified = True
                otp_record.save()
                
                student.is_mobile_verified = True
                student.save()
                
                # Clear session
                if 'verify_mobile' in request.session:
                    del request.session['verify_mobile']
                
                messages.success(request, 'Mobile number verified successfully!')
                return redirect('users:student_profile')
            else:
                messages.error(request, 'Invalid or expired OTP. Please try again.')
    else:
        form = OTPVerificationForm()
    
    context = {
        'form': form,
        'mobile_number': mobile_number,
        'title': 'Verify OTP'
    }
    return render(request, 'users/verify_otp.html', context)


# Project Management Views
@login_required
@user_passes_test(is_student)
def manage_projects(request):
    """Add/view student projects"""
    from .models import StudentProject
    from .forms import StudentProjectForm
    
    student = request.user.student_profile
    projects = student.projects.all()
    
    if request.method == 'POST':
        form = StudentProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.student = student
            project.save()
            messages.success(request, 'Project added successfully!')
            return redirect('users:manage_projects')
    else:
        form = StudentProjectForm()
    
    context = {
        'form': form,
        'projects': projects,
        'title': 'My Projects'
    }
    return render(request, 'users/manage_projects.html', context)


@login_required
@user_passes_test(is_student)
def delete_project(request, pk):
    """Delete a project"""
    from .models import StudentProject
    
    project = get_object_or_404(StudentProject, pk=pk, student=request.user.student_profile)
    
    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Project deleted successfully!')
        return redirect('users:manage_projects')
    
    context = {'project': project}
    return render(request, 'users/delete_project_confirm.html', context)

