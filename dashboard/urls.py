from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_home, name='home'),
    path('students/', views.manage_students, name='manage_students'),
    path('drives/', views.manage_drives, name='manage_drives'),
    path('drive/<int:pk>/statistics/', views.drive_statistics, name='drive_statistics'),
]
