from django.contrib import admin
from .models import (
    Program, Faculty, NonTeachingStaff, Facility, 
    GalleryImage, ContactMessage, Feedback
)


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ['name', 'full_name', 'duration', 'is_active']
    list_filter = ['is_active', 'name']
    search_fields = ['name', 'full_name']
    ordering = ['name']


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['name', 'qualification', 'subject', 'experience_years', 'is_active']
    list_filter = ['is_active', 'subject']
    search_fields = ['name', 'qualification', 'subject']
    ordering = ['name']


@admin.register(NonTeachingStaff)
class NonTeachingStaffAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'department', 'is_active']
    list_filter = ['is_active', 'department', 'role']
    search_fields = ['name', 'role', 'department']
    ordering = ['name']


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'description']
    ordering = ['order', 'name']


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'uploaded_at', 'is_active']
    list_filter = ['is_active', 'category', 'uploaded_at']
    search_fields = ['title', 'description']
    ordering = ['-uploaded_at']
    date_hierarchy = 'uploaded_at'


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'submitted_at', 'is_read']
    list_filter = ['is_read', 'submitted_at']
    search_fields = ['name', 'email', 'message']
    ordering = ['-submitted_at']
    date_hierarchy = 'submitted_at'
    readonly_fields = ['name', 'email', 'message', 'submitted_at']
    
    def has_add_permission(self, request):
        return False


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'rating', 'submitted_at', 'is_approved']
    list_filter = ['is_approved', 'rating', 'submitted_at']
    search_fields = ['name', 'email', 'message']
    ordering = ['-submitted_at']
    date_hierarchy = 'submitted_at'
    readonly_fields = ['name', 'email', 'rating', 'message', 'submitted_at']
    actions = ['approve_feedback', 'unapprove_feedback']
    
    def approve_feedback(self, request, queryset):
        updated = queryset.update(is_approved=True)
        self.message_user(request, f'{updated} feedback(s) approved.')
    approve_feedback.short_description = 'Approve selected feedback'
    
    def unapprove_feedback(self, request, queryset):
        updated = queryset.update(is_approved=False)
        self.message_user(request, f'{updated} feedback(s) unapproved.')
    unapprove_feedback.short_description = 'Unapprove selected feedback'
    
    def has_add_permission(self, request):
        return False
