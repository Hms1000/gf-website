from django.db import models
from django.core.validators import MinValueValidator

# Category for each service type belongs to
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name


# Service types from different categories
class ServiceType(models.Model):
    category = models.ForeignKey("Category", related_name="service_types", on_delete=models.PROTECT)
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)

    class FlowType(models.TextChoices):
        INQUIRY = 'Inquiry'
        APPLICATION = 'Application'
    
    flow_type = models.CharField(max_length=20, choices=FlowType.choices)
    description = models.TextField()
    fee = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name   

# Required documents for each service
class RequiredDocument(models.Model):
    service = models.ForeignKey("ServiceType", related_name="required_documents", on_delete=models.CASCADE)
    label = models.CharField(max_length=100)
    hint = models.TextField(blank=True)
    is_required = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['display_order', 'label']
    
    def __str__(self):
        return self.label

