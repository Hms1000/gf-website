from django.contrib import admin
from .models import Application

# Register your models here.
@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('reference', 'applicant', 'service', 'status', 'created_at')
    list_filter = ('status', 'service')
    search_fields = ('reference', 'applicant__email')
    readonly_fields = ('reference', 'token', 'created_at', 'updated_at')