from django.db import models
from django.contrib.auth.models import User
from users.models import StudentProfile
from jobs.models import Drive


class Application(models.Model):
    STATUS_CHOICES = [
        ('applied', 'Applied'),
        ('shortlisted', 'Shortlisted'),
        ('selected', 'Selected'),
        ('rejected', 'Rejected'),
    ]
    
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='applications')
    drive = models.ForeignKey(Drive, on_delete=models.CASCADE, related_name='applications')
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    
    # Interview details
    interview_date = models.DateTimeField(null=True, blank=True)
    interview_location = models.CharField(max_length=255, blank=True)
    result_notes = models.TextField(blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['student', 'drive']
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['student', 'status']),
            models.Index(fields=['drive']),
        ]
    
    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.drive.company_name}"
