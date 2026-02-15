from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class StudentProfile(models.Model):
    BRANCH_CHOICES = [
        ('CS', 'Computer Science'),
        ('IT', 'Information Technology'),
        ('ECE', 'Electronics & Communication'),
        ('ME', 'Mechanical Engineering'),
        ('CE', 'Civil Engineering'),
        ('EE', 'Electrical Engineering'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    
    # Profile Photo
    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)
    
    # Verification flags
    is_email_verified = models.BooleanField(default=False)
    is_mobile_verified = models.BooleanField(default=False)
    
    # Contact Information
    mobile_number = models.CharField(max_length=15, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    
    # Basic Info
    college = models.CharField(max_length=255)
    branch = models.CharField(max_length=10, choices=BRANCH_CHOICES)
    roll_no = models.CharField(max_length=50, unique=True)
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField(blank=True)
    
    # Educational Details
    percentage_10th = models.FloatField(
        validators=[MinValueValidator(0.0), MaxValueValidator(100.0)],
        blank=True, null=True,
        help_text="10th Standard Percentage"
    )
    percentage_12th = models.FloatField(
        validators=[MinValueValidator(0.0), MaxValueValidator(100.0)],
        blank=True, null=True,
        help_text="12th Standard Percentage"
    )
    cgpa = models.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(10.0)])
    year_of_passing = models.IntegerField(blank=True, null=True, help_text="Year of Graduation")
    
    # Skills and Experience
    skills = models.TextField(blank=True, help_text="Comma-separated skills")
    hobbies = models.TextField(blank=True)
    certifications = models.TextField(blank=True, help_text="List your certifications")
    internship_experience = models.TextField(blank=True, help_text="Describe your internship experience")
    
    # Resume
    resume = models.FileField(upload_to='resumes/')
    
    # Placement Status
    placed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.branch}"
    
    class Meta:
        ordering = ['-created_at']


class AdminProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='admin_profile')
    department = models.CharField(max_length=100, blank=True)
    designation = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} (Admin)"
    
    class Meta:
        ordering = ['-created_at']


class StudentProject(models.Model):
    """Student projects - multiple projects per student"""
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.title}"
    
    class Meta:
        ordering = ['-created_at']


class OTP(models.Model):
    """Temporary OTP storage for mobile verification"""
    mobile_number = models.CharField(max_length=15)
    otp_code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_verified = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.mobile_number} - {self.otp_code}"
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "OTP"
        verbose_name_plural = "OTPs"

