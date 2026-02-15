from django.contrib import admin
from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['get_student_name', 'get_company_name', 'status', 'created_at', 'updated_at']
    list_filter = ['status', 'created_at', 'drive__company_name']
    search_fields = ['student__user__first_name', 'student__user__last_name', 'drive__company_name']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Application Info', {
            'fields': ('student', 'drive', 'status')
        }),
        ('Interview Details', {
            'fields': ('interview_date', 'interview_location', 'result_notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_student_name(self, obj):
        return obj.student.user.get_full_name()
    get_student_name.short_description = 'Student'
    
    def get_company_name(self, obj):
        return obj.drive.company_name
    get_company_name.short_description = 'Company'
