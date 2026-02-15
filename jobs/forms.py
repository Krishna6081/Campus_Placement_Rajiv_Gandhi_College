from django import forms
from .models import Drive


class DriveForm(forms.ModelForm):
    branches_eligible = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'e.g., CS,IT,ECE (comma-separated)',
            'help_text': 'Comma-separated branch codes'
        }),
        help_text='Comma-separated branch codes: CS,IT,ECE,ME,CE,EE'
    )
    
    class Meta:
        model = Drive
        fields = [
            'company_name', 'job_title', 'description', 'salary', 'location',
            'eligibility_cgpa', 'branches_eligible', 'drive_date', 'application_deadline',
            'job_type', 'status'
        ]
        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Company Name'}),
            'job_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Job Title'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Job Description',
                'rows': 5
            }),
            'salary': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 5-7 LPA'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location'}),
            'eligibility_cgpa': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Minimum CGPA',
                'step': '0.01',
                'min': '0'
            }),
            'drive_date': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
            'application_deadline': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
            'job_type': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def clean_branches_eligible(self):
        branches = self.cleaned_data.get('branches_eligible', '')
        valid_branches = ['CS', 'IT', 'ECE', 'ME', 'CE', 'EE']
        branch_list = [b.strip().upper() for b in branches.split(',')]
        
        for branch in branch_list:
            if branch and branch not in valid_branches:
                raise forms.ValidationError(f'Invalid branch: {branch}')
        
        return ','.join(branch_list)


class DriveSearchForm(forms.Form):
    search = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search by company or job title'
        })
    )
    branch = forms.MultipleChoiceField(
        choices=[
            ('CS', 'Computer Science'),
            ('IT', 'Information Technology'),
            ('ECE', 'Electronics & Communication'),
            ('ME', 'Mechanical Engineering'),
            ('CE', 'Civil Engineering'),
            ('EE', 'Electrical Engineering'),
        ],
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'})
    )
    location = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Filter by location'
        })
    )
    job_type = forms.ChoiceField(
        choices=[
            ('', 'All Types'),
            ('full-time', 'Full Time'),
            ('internship', 'Internship'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
