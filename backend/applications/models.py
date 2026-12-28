import secrets
from django.db import models
from django.utils import timezone

def generate_token():
    return secrets.token_urlsafe(32)

# Create your models here.
class Application(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        AWAITING_DOCUMENTS = "awaiting_documents", "Awaiting_Documents"
        APPOINTMENT_SCHEDULED =  "appointment_scheduled", "Appointment_Scheduled"
        SUBMITTED =  "submitted", "Submitted"
    
    applicant = models.ForeignKey('applicants.Applicant', related_name="applications", on_delete=models.PROTECT)
    service = models.ForeignKey('services.ServiceType', related_name="applications", on_delete=models.PROTECT)
    reference = models.CharField(max_length=30, unique=True, blank=True, null=True, editable=False)
    token = models.CharField(unique=True, default=generate_token, max_length=64, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=30, choices=Status.choices, default=Status.PENDING)

    class Meta:
        ordering = ["-created_at"]
        
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if not self.reference:
            # Generate a unique reference
            self.reference = f"APP-{self.created_at.year}-{self.pk:04d}"
        super().save(update_fields=['reference'])

    def __str__(self) -> str:
        return f"Application {self.reference} - {self.get_status_display()}"
   
    