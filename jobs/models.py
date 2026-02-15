from django.db import models
from django.contrib.auth.models import User
from users.models import StudentProfile
from django.core.validators import MinValueValidator


class Drive(models.Model):
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
    ]
    
    company_name = models.CharField(max_length=255)
    job_title = models.CharField(max_length=255)
    description = models.TextField()
    salary = models.CharField(max_length=100, help_text="e.g., 5-7 LPA")
    location = models.CharField(max_length=255)
    eligibility_cgpa = models.FloatField(validators=[MinValueValidator(0.0)], help_text="Minimum CGPA required")
    
    # Eligible branches (multiple select)
    branches_eligible = models.CharField(
        max_length=100,
        help_text="Comma-separated branch codes: CS,IT,ECE,ME,CE,EE"
    )
    
    drive_date = models.DateTimeField()
    application_deadline = models.DateTimeField()
    
    # Role and requirements
    job_type = models.CharField(
        max_length=20,
        choices=[
            ('full-time', 'Full Time'),
            ('internship', 'Internship'),
        ],
        default='full-time'
    )
    
    # Admin details
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_drives')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.company_name} - {self.job_title}"
    
    def is_eligible(self, student):
        """Check if student is eligible for this drive"""
        eligible = [b.strip() for b in self.branches_eligible.split(',') if b.strip()]
        return (
            student.cgpa >= self.eligibility_cgpa and
            student.branch in eligible and
            not student.placed
        )
    
    def get_eligible_branches(self):
        """Get list of eligible branches (stripped of whitespace)"""
        return [b.strip() for b in self.branches_eligible.split(',') if b.strip()]
    
    def is_deadline_passed(self):
        """Check if application deadline has passed"""
        from django.utils import timezone
        return timezone.now() > self.application_deadline
    
    class Meta:
        ordering = ['-drive_date']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['drive_date']),
        ]
