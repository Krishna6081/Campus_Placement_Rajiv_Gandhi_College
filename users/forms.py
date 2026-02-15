from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import StudentProfile, AdminProfile, StudentProject, OTP


class StudentSignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email'
    }))
    first_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'First Name'
    }))
    last_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Last Name'
    }))
    mobile_number = forms.CharField(max_length=15, required=False, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Mobile Number (10 digits)'
    }))
    
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Password'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirm Password'})
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(username=email).exists():
            raise forms.ValidationError('Email already registered.')
        return email
    
    def clean_mobile_number(self):
        mobile = self.cleaned_data.get('mobile_number')
        if mobile:
            # Remove spaces and validate format
            mobile = mobile.replace(' ', '').replace('-', '')
            if not mobile.isdigit() or len(mobile) != 10:
                raise forms.ValidationError('Mobile number must be 10 digits.')
        return mobile
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class StudentProfileForm(forms.ModelForm):
    resume = forms.FileField(
        required=True,
        widget=forms.FileInput(attrs={'class': 'form-control', 'accept': '.pdf,.doc,.docx'}),
        help_text='Upload PDF, DOC or DOCX (max 5MB)'
    )

    class Meta:
        model = StudentProfile
        fields = ['college', 'branch', 'roll_no', 'cgpa', 'date_of_birth', 'address', 'resume']
        widgets = {
            'college': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'College Name'}),
            'branch': forms.Select(attrs={'class': 'form-control'}),
            'roll_no': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Roll Number'}),
            'cgpa': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'CGPA (0-10)', 'step': '0.01', 'min': '0', 'max': '10'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Address', 'rows': 3}),
        }

    def clean_resume(self):
        resume = self.cleaned_data.get('resume')
        if not resume:
            raise forms.ValidationError('Resume file is required.')
        max_size = 5 * 1024 * 1024  # 5MB
        if resume.size > max_size:
            raise forms.ValidationError('Resume file must be 5MB or smaller.')
        allowed = ('.pdf', '.doc', '.docx')
        if not any(resume.name.lower().endswith(ext) for ext in allowed):
            raise forms.ValidationError('Only PDF, DOC and DOCX files are allowed.')
        return resume


class StudentProfileUpdateForm(forms.ModelForm):
    first_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'First Name'
    }))
    last_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Last Name'
    }))
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email'
    }))
    
    class Meta:
        model = StudentProfile
        fields = [
            'profile_photo', 'college', 'branch', 'roll_no', 'cgpa', 
            'mobile_number', 'phone', 'date_of_birth', 'address',
            'percentage_10th', 'percentage_12th', 'year_of_passing',
            'skills', 'hobbies', 'certifications', 'internship_experience',
            'resume'
        ]
        widgets = {
            'profile_photo': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'college': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'College Name'}),
            'branch': forms.Select(attrs={'class': 'form-control'}),
            'roll_no': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Roll Number'}),
            'cgpa': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'CGPA (0-10)', 'step': '0.01', 'min': '0', 'max': '10'}),
            'mobile_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Mobile Number'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Alternate Phone'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Address', 'rows': 3}),
            'percentage_10th': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '10th %', 'step': '0.01'}),
            'percentage_12th': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '12th %', 'step': '0.01'}),
            'year_of_passing': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Year of Passing'}),
            'skills': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'e.g., Python, Django, JavaScript', 'rows': 3}),
            'hobbies': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your hobbies', 'rows': 3}),
            'certifications': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'List your certifications', 'rows': 3}),
            'internship_experience': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Describe internships', 'rows': 4}),
            'resume': forms.FileInput(attrs={'class': 'form-control', 'accept': '.pdf,.doc,.docx'}),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['first_name'].initial = user.first_name
            self.fields['last_name'].initial = user.last_name
            self.fields['email'].initial = user.email


class AdminSignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email'
    }))
    first_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'First Name'
    }))
    last_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Last Name'
    }))
    
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Password'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirm Password'})
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(username=email).exists():
            raise forms.ValidationError('Email already registered.')
        return email
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email']
        user.is_staff = True
        if commit:
            user.save()
        return user


class AdminProfileForm(forms.ModelForm):
    class Meta:
        model = AdminProfile
        fields = ['department', 'designation']
        widgets = {
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Department'}),
            'designation': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Designation (TPO/Coordinator)'}),
        }


class OTPVerificationForm(forms.Form):
    """Form for OTP verification"""
    otp_code = forms.CharField(
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter 6-digit OTP',
            'pattern': '[0-9]{6}',
            'inputmode': 'numeric'
        }),
        help_text='Enter the 6-digit OTP sent to your mobile'
    )
    
    def clean_otp_code(self):
        otp = self.cleaned_data.get('otp_code')
        if not otp.isdigit():
            raise forms.ValidationError('OTP must contain only digits.')
        return otp


from .models import StudentProject

class StudentProjectForm(forms.ModelForm):
    """Form for adding/editing student projects"""
    class Meta:
        model = StudentProject
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Project Title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe your project...',
                'rows': 4
            }),
        }

