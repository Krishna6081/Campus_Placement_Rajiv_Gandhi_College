"""
Integration tests to verify college module doesn't conflict with existing features
"""
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()


class IntegrationTest(TestCase):
    """Test that college module integrates properly with existing features"""
    
    def setUp(self):
        self.client = Client()
    
    def test_home_page_accessible(self):
        """Test main home page still works"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
    
    def test_jobs_page_accessible(self):
        """Test jobs page still works"""
        response = self.client.get(reverse('jobs:job_list'))
        self.assertEqual(response.status_code, 200)
    
    def test_user_login_pages_accessible(self):
        """Test login pages still work"""
        response = self.client.get(reverse('users:student_login'))
        self.assertEqual(response.status_code, 200)
        
        response = self.client.get(reverse('users:admin_login'))
        self.assertEqual(response.status_code, 200)
    
    def test_college_urls_dont_conflict(self):
        """Ensure college URLs don't interfere with existing URLs"""
        # Test that both college and existing URLs work
        college_response = self.client.get(reverse('college:home'))
        jobs_response = self.client.get(reverse('jobs:job_list'))
        
        self.assertEqual(college_response.status_code, 200)
        self.assertEqual(jobs_response.status_code, 200)
    
    def test_admin_accessible(self):
        """Test admin panel is accessible"""
        response = self.client.get('/admin/')
        # Should redirect to login or show login page
        self.assertIn(response.status_code, [200, 302])
    
    def test_navigation_links_in_base(self):
        """Test that navigation includes college dropdown"""
        response = self.client.get(reverse('home'))
        # Check for College dropdown in navigation
        self.assertContains(response, 'College')
        self.assertContains(response, 'collegeDropdown')
    
    def test_all_college_pages_accessible(self):
        """Test all 9 college pages are accessible"""
        college_urls = [
            'college:home',
            'college:about',
            'college:programs',
            'college:admissions',
            'college:faculty',
            'college:facilities',
            'college:gallery',
            'college:contact',
            'college:feedback',
        ]
        
        for url_name in college_urls:
            with self.subTest(url=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)


class NavigationFlowTest(TestCase):
    """Test navigation between pages works smoothly"""
    
    def setUp(self):
        self.client = Client()
    
    def test_home_to_college_navigation(self):
        """Test navigating from main home to college home"""
        # Get main home
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        
        # Navigate to college
        response = self.client.get(reverse('college:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'college/home.html')
    
    def test_college_internal_navigation(self):
        """Test navigating between college pages"""
        # Start at home
        response = self.client.get(reverse('college:home'))
        self.assertEqual(response.status_code, 200)
        
        # Navigate to programs
        response = self.client.get(reverse('college:programs'))
        self.assertEqual(response.status_code, 200)
        
        # Navigate to admissions
        response = self.client.get(reverse('college:admissions'))
        self.assertEqual(response.status_code, 200)
        
        # Navigate to contact
        response = self.client.get(reverse('college:contact'))
        self.assertEqual(response.status_code, 200)
    
    def test_college_to_jobs_navigation(self):
        """Test navigating from college to jobs section"""
        # Start in college
        response = self.client.get(reverse('college:home'))
        self.assertEqual(response.status_code, 200)
        
        # Navigate to jobs
        response = self.client.get(reverse('jobs:job_list'))
        self.assertEqual(response.status_code, 200)
    
    def test_breadcrumb_context(self):
        """Test that pages have proper context"""
        response = self.client.get(reverse('college:about'))
        self.assertEqual(response.status_code, 200)
        # Check page_title is passed in context
        self.assertIn('page_title', response.context)
