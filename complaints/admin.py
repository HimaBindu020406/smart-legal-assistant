"""
Django admin configuration for the complaints app.
"""
from django.contrib import admin
from .models import Complaint, ComplaintType, ComplaintTemplate, SubmittedComplaint


@admin.register(ComplaintType)
class ComplaintTypeAdmin(admin.ModelAdmin):
    """Admin for complaint types."""
    list_display = ['name', 'department', 'description']
    search_fields = ['name', 'department']
    list_filter = ['name']


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    """Admin for complaints."""
    list_display = ['id', 'user_name', 'complaint_type', 'title', 'status', 'created_at']
    list_filter = ['status', 'complaint_type', 'created_at']
    search_fields = ['user_name', 'user_email', 'title', 'description']
    readonly_fields = ['created_at', 'updated_at', 'generated_complaint']
    
    fieldsets = (
        ('Complainant Information', {
            'fields': ('user', 'user_name', 'user_email', 'user_phone', 'user_address')
        }),
        ('Complaint Details', {
            'fields': ('complaint_type', 'title', 'description', 'incident_date', 'incident_location')
        }),
        ('Generated Content', {
            'fields': ('generated_complaint', 'suggested_department', 'status'),
            'classes': ('collapse',),
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )
    
    actions = ['mark_as_submitted', 'mark_as_closed']
    
    def mark_as_submitted(self, request, queryset):
        """Mark selected complaints as submitted."""
        updated = queryset.update(status='submitted')
        self.message_user(request, f'{updated} complaints marked as submitted.')
    
    def mark_as_closed(self, request, queryset):
        """Mark selected complaints as closed."""
        updated = queryset.update(status='closed')
        self.message_user(request, f'{updated} complaints marked as closed.')


@admin.register(ComplaintTemplate)
class ComplaintTemplateAdmin(admin.ModelAdmin):
    """Admin for complaint templates."""
    list_display = ['complaint_type', 'language', 'created_at']
    list_filter = ['language', 'complaint_type']
    search_fields = ['complaint_type__name']


@admin.register(SubmittedComplaint)
class SubmittedComplaintAdmin(admin.ModelAdmin):
    """Admin for submitted complaints."""
    list_display = ['reference_id', 'complaint', 'recipient_department', 'submission_method', 'submitted_date']
    list_filter = ['submission_method', 'submitted_date', 'acknowledgment_received']
    search_fields = ['reference_id', 'complaint__user_name', 'submitted_to_email']
    readonly_fields = ['reference_id', 'submitted_date']


# Customize admin site
admin.site.site_header = "Smart Legal Assistant Admin"
admin.site.site_title = "Smart Legal Assistant"
admin.site.index_title = "Welcome to the Admin Panel"
