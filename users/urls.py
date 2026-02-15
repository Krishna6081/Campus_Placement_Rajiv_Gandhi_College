from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('student-signup/', views.student_signup, name='student_signup'),
    path('admin-signup/', views.admin_signup, name='admin_signup'),
    path('login/', views.login_view, name='login'),  # Legacy, redirects to student login
    path('login/student/', views.student_login, name='student_login'),
    path('login/admin/', views.admin_login, name='admin_login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/student/', views.student_profile, name='student_profile'),
    path('profile/student/info/', views.student_info, name='student_info'),
    path('profile/student/info/update/', views.student_info_update, name='student_info_update'),
    path('profile/student/update/', views.student_profile_update, name='student_profile_update'),
    path('profile/admin/', views.admin_profile, name='admin_profile'),
    
    # Email Verification
    path('email-verification-pending/', views.email_verification_pending, name='email_verification_pending'),
    path('verify-email/<uidb64>/<token>/', views.verify_email, name='verify_email'),
    
    # OTP Verification
    path('request-otp/', views.request_otp, name='request_otp'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    
    # Project Management
    path('projects/', views.manage_projects, name='manage_projects'),
    path('projects/delete/<int:pk>/', views.delete_project, name='delete_project'),
]
