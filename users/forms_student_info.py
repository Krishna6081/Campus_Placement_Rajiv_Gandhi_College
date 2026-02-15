from django import forms
from .models import StudentProfile

class StudentInfoUpdateForm(forms.ModelForm):
    """Form for updating educational background, skills, and experience"""
    
    class Meta:
        model = StudentProfile
        fields = [
            # Educational Background
            'percentage_10th',
            'percentage_12th',
            'year_of_passing',
            # Skills & Certifications
            'skills',
            'certifications',
            # Experience & Activities
            'internship_experience',
            'hobbies',
        ]
        widgets = {
            'percentage_10th': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., 85.5',
                'step': '0.01'
            }),
            'percentage_12th': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., 88.0',
                'step': '0.01'
            }),
            'year_of_passing': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., 2024'
            }),
            'skills': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Python, Django, JavaScript, React (comma-separated)'
            }),
            'certifications': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'List your certifications, one per line'
            }),
            'internship_experience': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe your internship experiences'
            }),
            'hobbies': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Your hobbies and interests'
            }),
        }
        labels = {
            'percentage_10th': '10th Class Percentage',
            'percentage_12th': '12th Class Percentage',
            'year_of_passing': 'Year of Passing (Graduation)',
            'skills': 'Technical Skills',
            'certifications': 'Certifications',
            'internship_experience': 'Internship Experience',
            'hobbies': 'Hobbies & Interests',
        }
