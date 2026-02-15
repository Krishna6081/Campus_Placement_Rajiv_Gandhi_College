from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Program, Faculty, NonTeachingStaff, Facility, GalleryImage, Feedback
from .forms import ContactForm, FeedbackForm, FacultyForm, NonTeachingStaffForm, GalleryImageForm


def is_staff_user(user):
    """Check if user is staff/admin"""
    return user.is_authenticated and user.is_staff


def home(request):
    """College home page"""
    context = {
        'page_title': 'Home',
    }
    return render(request, 'college/home.html', context)


def about(request):
    """About the college"""
    context = {
        'page_title': 'About Us',
    }
    return render(request, 'college/about.html', context)


def programs(request):
    """Academic programs"""
    programs_list = Program.objects.filter(is_active=True)
    context = {
        'page_title': 'Programs',
        'programs': programs_list,
    }
    return render(request, 'college/programs.html', context)


def admissions(request):
    """Admissions information"""
    context = {
        'page_title': 'Admissions',
    }
    return render(request, 'college/admissions.html', context)


def faculty(request):
    """Faculty members"""
    teaching_faculty = Faculty.objects.filter(is_active=True)
    non_teaching_staff = NonTeachingStaff.objects.filter(is_active=True)
    context = {
        'page_title': 'Faculty',
        'teaching_faculty': teaching_faculty,
        'non_teaching_staff': non_teaching_staff,
    }
    return render(request, 'college/faculty.html', context)


# Faculty CRUD Views
@login_required
@user_passes_test(is_staff_user)
def faculty_create(request):
    """Create new faculty member"""
    if request.method == 'POST':
        form = FacultyForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Faculty member added successfully!')
            return redirect('college:faculty')
    else:
        form = FacultyForm()
    
    context = {
        'page_title': 'Add Faculty',
        'form': form,
        'form_title': 'Add Teaching Faculty',
        'cancel_url': 'college:faculty',
    }
    return render(request, 'college/faculty_form.html', context)


@login_required
@user_passes_test(is_staff_user)
def faculty_edit(request, pk):
    """Edit existing faculty member"""
    faculty_member = get_object_or_404(Faculty, pk=pk)
    if request.method == 'POST':
        form = FacultyForm(request.POST, request.FILES, instance=faculty_member)
        if form.is_valid():
            form.save()
            messages.success(request, 'Faculty member updated successfully!')
            return redirect('college:faculty')
    else:
        form = FacultyForm(instance=faculty_member)
    
    context = {
        'page_title': 'Edit Faculty',
        'form': form,
        'form_title': f'Edit {faculty_member.name}',
        'cancel_url': 'college:faculty',
        'is_edit': True,
    }
    return render(request, 'college/faculty_form.html', context)


@login_required
@user_passes_test(is_staff_user)
def faculty_delete(request, pk):
    """Delete faculty member"""
    faculty_member = get_object_or_404(Faculty, pk=pk)
    if request.method == 'POST':
        name = faculty_member.name
        faculty_member.delete()
        messages.success(request, f'{name} has been removed from faculty.')
        return redirect('college:faculty')
    return redirect('college:faculty')


# Non-Teaching Staff CRUD Views
@login_required
@user_passes_test(is_staff_user)
def staff_create(request):
    """Create new staff member"""
    if request.method == 'POST':
        form = NonTeachingStaffForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Staff member added successfully!')
            return redirect('college:faculty')
    else:
        form = NonTeachingStaffForm()
    
    context = {
        'page_title': 'Add Staff',
        'form': form,
        'form_title': 'Add Non-Teaching Staff',
        'cancel_url': 'college:faculty',
    }
    return render(request, 'college/faculty_form.html', context)


@login_required
@user_passes_test(is_staff_user)
def staff_edit(request, pk):
    """Edit existing staff member"""
    staff_member = get_object_or_404(NonTeachingStaff, pk=pk)
    if request.method == 'POST':
        form = NonTeachingStaffForm(request.POST, request.FILES, instance=staff_member)
        if form.is_valid():
            form.save()
            messages.success(request, 'Staff member updated successfully!')
            return redirect('college:faculty')
    else:
        form = NonTeachingStaffForm(instance=staff_member)
    
    context = {
        'page_title': 'Edit Staff',
        'form': form,
        'form_title': f'Edit {staff_member.name}',
        'cancel_url': 'college:faculty',
        'is_edit': True,
    }
    return render(request, 'college/faculty_form.html', context)


@login_required
@user_passes_test(is_staff_user)
def staff_delete(request, pk):
    """Delete staff member"""
    staff_member = get_object_or_404(NonTeachingStaff, pk=pk)
    if request.method == 'POST':
        name = staff_member.name
        staff_member.delete()
        messages.success(request, f'{name} has been removed from staff.')
        return redirect('college:faculty')
    return redirect('college:faculty')


def facilities(request):
    """College facilities"""
    facilities_list = Facility.objects.filter(is_active=True)
    context = {
        'page_title': 'Facilities',
        'facilities': facilities_list,
    }
    return render(request, 'college/facilities.html', context)


def gallery(request):
    """Photo gallery"""
    category = request.GET.get('category', None)
    
    if category:
        images = GalleryImage.objects.filter(is_active=True, category=category)
    else:
        images = GalleryImage.objects.filter(is_active=True)
    
    categories = GalleryImage.CATEGORY_CHOICES
    
    context = {
        'page_title': 'Gallery',
        'images': images,
        'categories': categories,
        'selected_category': category,
    }
    return render(request, 'college/gallery.html', context)


# Gallery CRUD Views
@login_required
@user_passes_test(is_staff_user)
def gallery_create(request):
    """Upload new gallery image"""
    if request.method == 'POST':
        form = GalleryImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Image uploaded successfully!')
            return redirect('college:gallery')
    else:
        form = GalleryImageForm()
    
    context = {
        'page_title': 'Upload Image',
        'form': form,
        'form_title': 'Upload Gallery Image',
        'cancel_url': 'college:gallery',
    }
    return render(request, 'college/faculty_form.html', context)


@login_required
@user_passes_test(is_staff_user)
def gallery_edit(request, pk):
    """Edit existing gallery image"""
    image = get_object_or_404(GalleryImage, pk=pk)
    if request.method == 'POST':
        form = GalleryImageForm(request.POST, request.FILES, instance=image)
        if form.is_valid():
            form.save()
            messages.success(request, 'Image updated successfully!')
            return redirect('college:gallery')
    else:
        form = GalleryImageForm(instance=image)
    
    context = {
        'page_title': 'Edit Image',
        'form': form,
        'form_title': f'Edit {image.title}',
        'cancel_url': 'college:gallery',
        'is_edit': True,
    }
    return render(request, 'college/faculty_form.html', context)


@login_required
@user_passes_test(is_staff_user)
def gallery_delete(request, pk):
    """Delete gallery image"""
    image = get_object_or_404(GalleryImage, pk=pk)
    if request.method == 'POST':
        title = image.title
        image.delete()
        messages.success(request, f'{title} has been deleted.')
        return redirect('college:gallery')
    return redirect('college:gallery')


def contact(request):
    """Contact page with form"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your message has been sent successfully. We will get back to you soon.')
            return redirect('college:contact')
    else:
        form = ContactForm()
    
    context = {
        'page_title': 'Contact Us',
        'form': form,
    }
    return render(request, 'college/contact.html', context)


def feedback_view(request):
    """Feedback page with form and testimonials"""
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your feedback! It will be reviewed and published soon.')
            return redirect('college:feedback')
    else:
        form = FeedbackForm()
    
    # Get approved feedback to display as testimonials
    testimonials = Feedback.objects.filter(is_approved=True).order_by('-submitted_at')[:6]
    
    context = {
        'page_title': 'Feedback',
        'form': form,
        'testimonials': testimonials,
    }
    return render(request, 'college/feedback.html', context)
