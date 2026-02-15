from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('<int:pk>/', views.job_detail, name='job_detail'),
    path('create/', views.create_drive, name='create_drive'),
    path('<int:pk>/edit/', views.edit_drive, name='edit_drive'),
    path('<int:pk>/delete/', views.delete_drive, name='delete_drive'),
]
