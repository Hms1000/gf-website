from django.db import models
from django.conf import settings

# Create your models here.
class EventLog(models.Model):
    class EventType(models.TextChoices):
        APPLICATION_SUBMITTED = 'application_submitted', 'Application Submitted'
        DOCUMENT_UPLOADED = 'document_uploaded', 'Document Uploaded'
        DOCUMENT_VERIFIED = 'document_verified', 'Document Verified'
        DOCUMENT_REJECTED = 'document_rejected', 'Document Rejected'
        APPLICATION_APPROVED = 'application_approved', 'Application Approved'
        APPLICATION_REJECTED = 'application_rejected', 'Application Rejected'
        APPLICATION_CREATED = 'application_created', 'Application Created'
        PAYMENT_CONFIRMED = 'payment_confirmed', 'Payment Confirmed'
        PAYMENT_FAILED = 'payment_failed', 'Payment Failed'
        STATUS_CHANGED = 'status_changed', 'Status Changed'
        EMAIL_SENT = 'email_sent', 'Email Sent'
        APPOINTMENT_SCHEDULED = 'appointment_scheduled', 'Appointment Scheduled'
        CALL_LOGGED = 'call_logged', 'Call Logged'
        DOCUMENT_REPLACED = 'document_replaced', 'Document Replaced'
        
    class ActorType(models.TextChoices):
        APPLICANT = 'applicant', 'Applicant'
        STAFF = 'staff', 'Staff'
        SYSTEM = 'system', 'System'
  
    application = models.ForeignKey('applications.Application', related_name="event_logs", on_delete=models.PROTECT)
    actor_type = models.CharField(max_length=20, choices=ActorType.choices, default=ActorType.SYSTEM )
    event_type = models.CharField(max_length=100, choices=EventType.choices)
    actor_user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    event_data = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
   
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Event Log"
        verbose_name_plural = "Event Logs"
    
    def __str__(self):
        return f"{self.application.reference} - {self.get_event_type_display()}"