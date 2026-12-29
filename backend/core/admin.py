from django.contrib import admin
from .models import EventLog

# Register your models here.
@admin.register(EventLog)
class EventLogAdmin(admin.ModelAdmin):
    list_display = ('event_type', 'application', 'created_at')
    list_filter = ('event_type', 'created_at')
    search_fields = ('event_type', 'application__reference')
    readonly_fields = ('created_at',)

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False