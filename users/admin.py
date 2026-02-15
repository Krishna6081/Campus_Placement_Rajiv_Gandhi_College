from django.contrib import admin
from .models import StudentProfile, AdminProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'college', 'branch', 'cgpa', 'placed', 'created_at']
    list_filter = ['branch', 'college', 'placed', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'user__email', 'roll_no']
    readonly_fields = ['created_at', 'updated_at']
    
    def get_full_name(self, obj):
        return obj.user.get_full_name()
    get_full_name.short_description = 'Name'


@admin.register(AdminProfile)
class AdminProfileAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'department', 'designation', 'created_at']
    list_filter = ['department', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'user__email']
    readonly_fields = ['created_at']
    
    def get_full_name(self, obj):
        return obj.user.get_full_name()
    get_full_name.short_description = 'Name'
