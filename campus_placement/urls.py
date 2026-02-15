"""
URL configuration for campus_placement project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('college-info/', TemplateView.as_view(template_name='college_info.html'), name='college_info'),
    path('users/', include('users.urls', namespace='users')),
    path('jobs/', include('jobs.urls', namespace='jobs')),
    path('applications/', include('applications.urls', namespace='applications')),
    path('dashboard/', include('dashboard.urls', namespace='dashboard')),
    path('college/', include('college.urls', namespace='college')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
