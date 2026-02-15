from django import forms
from .models import ContactMessage, Feedback, Faculty, NonTeachingStaff, GalleryImage


class ContactForm(forms.ModelForm):
    """Contact form for visitors"""
    
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Email',
                'required': True
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Your Message',
                'rows': 5,
                'required': True
            }),
        }


class FeedbackForm(forms.ModelForm):
    """Feedback form with rating"""
    
    RATING_CHOICES = [(i, f"{i} Star{'s' if i > 1 else ''}") for i in range(1, 6)]
    
    rating = forms.ChoiceField(
        choices=RATING_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        required=True
    )
    
    class Meta:
        model = Feedback
        fields = ['name', 'email', 'rating', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Email',
                'required': True
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Share your feedback...',
                'rows': 4,
                'required': True
            }),
        }


class FacultyForm(forms.ModelForm):
    """Form for adding/editing teaching faculty"""
    
    class Meta:
        model = Faculty
        fields = ['name', 'qualification', 'subject', 'experience_years', 'email', 'photo', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'qualification': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., M.Sc. Computer Science'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject Taught'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class NonTeachingStaffForm(forms.ModelForm):
    """Form for adding/editing non-teaching staff"""
    
    class Meta:
        model = NonTeachingStaff
        fields = ['name', 'role', 'department', 'photo', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'role': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Lab Assistant'}),
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Department'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class GalleryImageForm(forms.ModelForm):
    """Form for adding/editing gallery images"""
    
    class Meta:
        model = GalleryImage
        fields = ['title', 'image', 'category', 'description', 'is_active']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Image Title'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional description...'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
