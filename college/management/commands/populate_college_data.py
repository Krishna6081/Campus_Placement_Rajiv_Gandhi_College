"""
Management command to populate sample data for college module
Usage: python manage.py populate_college_data
"""
from django.core.management.base import BaseCommand
from college.models import Program, Faculty, NonTeachingStaff, Facility, GalleryImage, Feedback


class Command(BaseCommand):
    help = 'Populate sample data for college module'

    def handle(self, *args, **kwargs):
        self.stdout.write('Populating college data...')
        
        # Create Programs
        self.stdout.write('Creating programs...')
        Program.objects.get_or_create(
            name='BCA',
            defaults={
                'full_name': 'Bachelor of Computer Applications',
                'duration': '3 Years (6 Semesters)',
                'eligibility': '12th Pass from any recognized board with minimum 45% aggregate',
                'overview': 'A comprehensive program covering programming languages, database management, web development, software engineering, and modern application development frameworks.',
                'career_opportunities': 'Software Developer, Web Developer, Database Administrator, System Analyst, IT Consultant, Mobile App Developer',
                'is_active': True
            }
        )
        
        Program.objects.get_or_create(
            name='BCS',
            defaults={
                'full_name': 'Bachelor of Computer Science',
                'duration': '3 Years (6 Semesters)',
                'eligibility': '12th Pass with Mathematics with minimum 45% aggregate',
                'overview': 'Focused on computer science fundamentals, algorithms, data structures, operating systems, computer networks, and modern programming paradigms.',
                'career_opportunities': 'Software Engineer, Backend Developer, DevOps Engineer, Data Scientist, Research Analyst, System Architect',
                'is_active': True
            }
        )
        
        Program.objects.get_or_create(
            name='MSC_CS',
            defaults={
                'full_name': 'Master of Science in Computer Science',
                'duration': '2 Years (4 Semesters)',
                'eligibility': "Bachelor's degree in Computer Science or related field with minimum 50% aggregate",
                'overview': 'Advanced study in specialized areas including Artificial Intelligence, Machine Learning, Data Science, Cloud Computing, Cybersecurity, and Advanced Algorithms.',
                'career_opportunities': 'Senior Software Engineer, Data Scientist, AI/ML Engineer, Research Scientist, Technical Architect, Cloud Solutions Architect',
                'is_active': True
            }
        )
        
        # Create Sample Faculty
        self.stdout.write('Creating faculty...')
        Faculty.objects.get_or_create(
            name='Dr. Rajesh Kumar',
            defaults={
                'qualification': 'Ph.D. in Computer Science',
                'subject': 'Data Structures & Algorithms',
                'experience_years': 15,
                'email': 'rajesh.kumar@rgcnanded.in',
                'is_active': True
            }
        )
        
        Faculty.objects.get_or_create(
            name='Prof. Priya Sharma',
            defaults={
                'qualification': 'M.Tech in Software Engineering',
                'subject': 'Software Engineering & Design Patterns',
                'experience_years': 12,
                'email': 'priya.sharma@rgcnanded.in',
                'is_active': True
            }
        )
        
        Faculty.objects.get_or_create(
            name='Dr. Amit Patel',
            defaults={
                'qualification': 'Ph.D. in Artificial Intelligence',
                'subject': 'Machine Learning & AI',
                'experience_years': 10,
                'email': 'amit.patel@rgcnanded.in',
                'is_active': True
            }
        )
        
        Faculty.objects.get_or_create(
            name='Mrs. Sneha Deshmukh',
            defaults={
                'qualification': 'M.Sc. in Computer Science',
                'subject': 'Database Management Systems',
                'experience_years': 8,
                'email': 'sneha.deshmukh@rgcnanded.in',
                'is_active': True
            }
        )
        
        Faculty.objects.get_or_create(
            name='Prof. Vikram Singh',
            defaults={
                'qualification': 'M.Tech in Computer Networks',
                'subject': 'Computer Networks & Security',
                'experience_years': 14,
                'email': 'vikram.singh@rgcnanded.in',
                'is_active': True
            }
        )
        
        Faculty.objects.get_or_create(
            name='Dr. Kavita Reddy',
            defaults={
                'qualification': 'Ph.D. in Data Science',
                'subject': 'Data Analytics & Big Data',
                'experience_years': 9,
                'email': 'kavita.reddy@rgcnanded.in',
                'is_active': True
            }
        )
        
        # Create Non-Teaching Staff
        self.stdout.write('Creating non-teaching staff...')
        NonTeachingStaff.objects.get_or_create(
            name='Mr. Suresh Jadhav',
            defaults={
                'role': 'Head Librarian',
                'department': 'Library',
                'is_active': True
            }
        )
        
        NonTeachingStaff.objects.get_or_create(
            name='Mrs. Anita Kulkarni',
            defaults={
                'role': 'Lab Assistant',
                'department': 'Computer Lab',
                'is_active': True
            }
        )
        
        NonTeachingStaff.objects.get_or_create(
            name='Mr. Rahul Pawar',
            defaults={
                'role': 'System Administrator',
                'department': 'IT Department',
                'is_active': True
            }
        )
        
        NonTeachingStaff.objects.get_or_create(
            name='Mrs. Sunita Kale',
            defaults={
                'role': 'Office Clerk',
                'department': 'Administration',
                'is_active': True
            }
        )
        
        # Create Facilities
        self.stdout.write('Creating facilities...')
        Facility.objects.get_or_create(
            name='Computer Labs',
            defaults={
                'description': 'State-of-the-art computer laboratories equipped with latest hardware, software, and high-speed internet connectivity. Multiple labs dedicated for programming, networking, and project work.',
                'icon_class': 'bi bi-pc-display',
                'order': 1,
                'is_active': True
            }
        )
        
        Facility.objects.get_or_create(
            name='Library',
            defaults={
                'description': 'Well-stocked library with extensive collection of books, journals, magazines, and digital resources. Dedicated reading area with access to online databases and e-learning platforms.',
                'icon_class': 'bi bi-book',
                'order': 2,
                'is_active': True
            }
        )
        
        Facility.objects.get_or_create(
            name='Seminar Hall',
            defaults={
                'description': 'Modern seminar hall with capacity of 200+ seats, equipped with audio-visual facilities, projector, and sound system. Regular host to guest lectures, workshops, and technical events.',
                'icon_class': 'bi bi-people',
                'order': 3,
                'is_active': True
            }
        )
        
        Facility.objects.get_or_create(
            name='Wi-Fi Campus',
            defaults={
                'description': 'Entire campus covered with high-speed Wi-Fi connectivity enabling students to access online resources, collaborate on projects, and stay connected with the digital world.',
                'icon_class': 'bi bi-wifi',
                'order': 4,
                'is_active': True
            }
        )
        
        Facility.objects.get_or_create(
            name='Smart Classrooms',
            defaults={
                'description': 'Air-conditioned classrooms equipped with smart boards, projectors, and modern teaching aids. Comfortable seating arrangement and excellent acoustics for effective learning.',
                'icon_class': 'bi bi-door-open',
                'order': 5,
                'is_active': True
            }
        )
        
        Facility.objects.get_or_create(
            name='Sports Facilities',
            defaults={
                'description': 'Indoor and outdoor sports facilities promoting physical fitness and sportsmanship. Includes facilities for cricket, football, volleyball, badminton, and table tennis.',
                'icon_class': 'bi bi-trophy',
                'order': 6,
                'is_active': True
            }
        )
        
        # Create Sample Feedback (approved)
        self.stdout.write('Creating sample feedback...')
        Feedback.objects.get_or_create(
            email='student1@example.com',
            defaults={
                'name': 'Rahul Mehta',
                'rating': 5,
                'message': 'Excellent college with great faculty and modern infrastructure. The practical approach to teaching has helped me develop strong industry-ready skills.',
                'is_approved': True
            }
        )
        
        Feedback.objects.get_or_create(
            email='student2@example.com',
            defaults={
                'name': 'Priyanka Shah',
                'rating': 5,
                'message': 'Best decision to join RGC! The placement support and career guidance are outstanding. Faculty members are always ready to help.',
                'is_approved': True
            }
        )
        
        Feedback.objects.get_or_create(
            email='student3@example.com',
            defaults={
                'name': 'Abhishek Rao',
                'rating': 4,
                'message': 'Good college with experienced faculty. The computer labs are well-equipped and library has excellent collection of technical books.',
                'is_approved': True
            }
        )
        
        Feedback.objects.get_or_create(
            email='parent1@example.com',
            defaults={
                'name': 'Mrs. Sunita Patil',
                'rating': 5,
                'message': 'As a parent, I am very satisfied with the overall development of my child. The college provides a safe and conducive learning environment.',
                'is_approved': True
            }
        )
        
        self.stdout.write(self.style.SUCCESS('Successfully populated college data!'))
        self.stdout.write(f'- Programs: {Program.objects.count()}')
        self.stdout.write(f'- Faculty: {Faculty.objects.count()}')
        self.stdout.write(f'- Non-Teaching Staff: {NonTeachingStaff.objects.count()}')
        self.stdout.write(f'- Facilities: {Facility.objects.count()}')
        self.stdout.write(f'- Feedback: {Feedback.objects.filter(is_approved=True).count()} approved')
