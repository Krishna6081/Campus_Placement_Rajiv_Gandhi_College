"""
Unit tests for college app models, views, and forms
"""
from django.test import TestCase, Client
from django.urls import reverse
from college.models import Program, Faculty, Facility, ContactMessage, Feedback
from college.forms import ContactForm, FeedbackForm


class ProgramModelTest(TestCase):
    def setUp(self):
        self.program = Program.objects.create(
            name='BCA',
            full_name='Bachelor of Computer Applications',
            duration='3 Years',
            eligibility='12th Pass',
            overview='Computer Applications',
            career_opportunities='Software Developer',
            is_active=True
        )
    
    def test_program_creation(self):
        self.assertEqual(self.program.name, 'BCA')
        self.assertEqual(str(self.program), 'Bachelor of Computer Applications')
        self.assertTrue(self.program.is_active)


class FacultyModelTest(TestCase):
    def setUp(self):
        self.faculty = Faculty.objects.create(
            name='Dr. Test',
            qualification='Ph.D.',
            subject='Computer Science',
            experience_years=10,
            is_active=True
        )
    
    def test_faculty_creation(self):
        self.assertEqual(self.faculty.name, 'Dr. Test')
        self.assertEqual(self.faculty.experience_years, 10)
        self.assertTrue(self.faculty.is_active)


class CollegeViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
    
    def test_home_view(self):
        response = self.client.get(reverse('college:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/home.html')
    
    def test_about_view(self):
        response = self.client.get(reverse('college:about'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/about.html')
    
    def test_programs_view(self):
        response = self.client.get(reverse('college:programs'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/programs.html')
    
    def test_admissions_view(self):
        response = self.client.get(reverse('college:admissions'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/admissions.html')
    
    def test_faculty_view(self):
        response = self.client.get(reverse('college:faculty'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/faculty.html')
    
    def test_facilities_view(self):
        response = self.client.get(reverse('college:facilities'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/facilities.html')
    
    def test_gallery_view(self):
        response = self.client.get(reverse('college:gallery'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/gallery.html')
    
    def test_contact_view_get(self):
        response = self.client.get(reverse('college:contact'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/contact.html')
        self.assertIsInstance(response.context['form'], ContactForm)
    
    def test_contact_view_post_valid(self):
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'message': 'This is a test message'
        }
        response = self.client.post(reverse('college:contact'), data)
        self.assertEqual(response.status_code, 302)  # Redirect after success
        self.assertEqual(ContactMessage.objects.count(), 1)
    
    def test_feedback_view_get(self):
        response = self.client.get(reverse('college:feedback'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/feedback.html')
        self.assertIsInstance(response.context['form'], FeedbackForm)
    
    def test_feedback_view_post_valid(self):
        data = {
            'name': 'Test Student',
            'email': 'student@example.com',
            'rating': '5',
            'message': 'Great college!'
        }
        response = self.client.post(reverse('college:feedback'), data)
        self.assertEqual(response.status_code, 302)  # Redirect after success
        self.assertEqual(Feedback.objects.count(), 1)
        feedback = Feedback.objects.first()
        self.assertFalse(feedback.is_approved)  # Should not be auto-approved


class ContactFormTest(TestCase):
    def test_valid_form(self):
        data = {
            'name': 'John Doe',
            'email': 'john@example.com',
            'message': 'Hello, this is a test message.'
        }
        form = ContactForm(data=data)
        self.assertTrue(form.is_valid())
    
    def test_invalid_email(self):
        data = {
            'name': 'John Doe',
            'email': 'invalid-email',
            'message': 'Test message'
        }
        form = ContactForm(data=data)
        self.assertFalse(form.is_valid())


class FeedbackFormTest(TestCase):
    def test_valid_form(self):
        data = {
            'name': 'Jane Smith',
            'email': 'jane@example.com',
            'rating': '4',
            'message': 'Good experience'
        }
        form = FeedbackForm(data=data)
        self.assertTrue(form.is_valid())
    
    def test_invalid_rating(self):
        data = {
            'name': 'Jane Smith',
            'email': 'jane@example.com',
            'rating': '10',  # Invalid - should be 1-5
            'message': 'Test'
        }
        form = FeedbackForm(data=data)
        self.assertFalse(form.is_valid())
