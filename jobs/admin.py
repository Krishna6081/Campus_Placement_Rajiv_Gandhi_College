from django.contrib import admin
from .models import Drive


@admin.register(Drive)
class DriveAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'job_title', 'salary', 'location', 'drive_date', 'status', 'created_at']
    list_filter = ['status', 'job_type', 'drive_date', 'created_at']
    search_fields = ['company_name', 'job_title', 'description', 'location']
    readonly_fields = ['created_at', 'updated_at', 'created_by']
    fieldsets = (
        ('Job Information', {
            'fields': ('company_name', 'job_title', 'description', 'job_type')
        }),
        ('Job Details', {
            'fields': ('salary', 'location', 'eligibility_cgpa', 'branches_eligible')
        }),
        ('Drive Dates', {
            'fields': ('drive_date', 'application_deadline')
        }),
        ('Status', {
            'fields': ('status', 'created_by')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)
