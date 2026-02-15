from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('apply/<int:pk>/', views.apply_for_job, name='apply_for_job'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('application/<int:pk>/', views.application_detail, name='application_detail'),
    path('application/<int:pk>/withdraw/', views.withdraw_application, name='withdraw_application'),
    path('drive/<int:drive_id>/manage/', views.manage_applications, name='manage_applications'),
    path('application/<int:pk>/update-status/', views.update_application_status, name='update_application_status'),
]
