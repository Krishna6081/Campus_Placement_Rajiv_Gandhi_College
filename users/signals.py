from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import StudentProfile, AdminProfile


@receiver(post_save, sender=User)
def ensure_user_profile(sender, instance, created, **kwargs):
    """
    Automatically create admin profile when staff user is created via admin
    """
    if created and instance.is_staff and not hasattr(instance, 'admin_profile'):
        AdminProfile.objects.create(user=instance)
