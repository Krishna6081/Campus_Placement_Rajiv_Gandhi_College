from django import forms
from .models import Application


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = []  # Students just apply, no fields to fill


class ApplicationStatusForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['status', 'interview_date', 'interview_location', 'result_notes']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
            'interview_date': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
            'interview_location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Interview Location'
            }),
            'result_notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Additional Notes (feedback, remarks)',
                'rows': 3
            }),
        }
