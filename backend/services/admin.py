from django.contrib import admin
from .models import Category, ServiceType, RequiredDocument

# Register your models here.
admin.site.register(Category)
admin.site.register(ServiceType)
admin.site.register(RequiredDocument)

