from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Program(models.Model):
    """Academic programs offered by the college"""
    PROGRAM_CHOICES = [
        ('BCA', 'Bachelor of Computer Applications'),
        ('BCS', 'Bachelor of Computer Science'),
        ('MSC_CS', 'M.Sc. Computer Science'),
    ]
    
    name = models.CharField(max_length=10, choices=PROGRAM_CHOICES, unique=True)
    full_name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50, help_text="e.g., 3 Years, 2 Years")
    eligibility = models.TextField(help_text="Eligibility criteria")
    overview = models.TextField(help_text="Program overview")
    career_opportunities = models.TextField(help_text="Career opportunities after completion")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.full_name


class Faculty(models.Model):
    """Teaching faculty members"""
    name = models.CharField(max_length=100)
    qualification = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    experience_years = models.PositiveIntegerField(help_text="Years of experience")
    photo = models.ImageField(upload_to='faculty_photos/', blank=True, null=True)
    email = models.EmailField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Faculty'
    
    def __str__(self):
        return self.name


class NonTeachingStaff(models.Model):
    """Non-teaching staff members"""
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, help_text="e.g., Librarian, Lab Assistant")
    department = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='staff_photos/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Non-Teaching Staff'
    
    def __str__(self):
        return f"{self.name} - {self.role}"


class Facility(models.Model):
    """College facilities"""
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='facilities/', blank=True, null=True)
    icon_class = models.CharField(max_length=50, blank=True, help_text="Bootstrap icon class")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Facilities'
    
    def __str__(self):
        return self.name


class GalleryImage(models.Model):
    """Gallery images"""
    CATEGORY_CHOICES = [
        ('CAMPUS', 'Campus'),
        ('EVENTS', 'Events'),
        ('LABS', 'Labs'),
        ('SPORTS', 'Sports'),
        ('OTHER', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='OTHER')
    description = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-submitted_at']
    
    def __str__(self):
        return f"Message from {self.name} - {self.submitted_at.strftime('%Y-%m-%d')}"


class Feedback(models.Model):
    """Student/visitor feedback"""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Rating from 1 to 5"
    )
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False, help_text="Show on website")
    
    class Meta:
        ordering = ['-submitted_at']
    
    def __str__(self):
        return f"Feedback from {self.name} - {self.rating} stars"
    
    def get_star_range(self):
        """Return range for template star rendering"""
        return range(self.rating)
    
    def get_empty_star_range(self):
        """Return range for empty stars"""
        return range(5 - self.rating)
