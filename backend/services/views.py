from .models import Category, ServiceType
from django.shortcuts import get_object_or_404, render

def service_list(request):
    categories = Category.objects.filter(is_active=True)
    return render(request, 'services/service_list.html', {'categories': categories})

def service_detail(request, slug):
    service = get_object_or_404(ServiceType, slug=slug, is_active=True)
    return render(request, 'services/service_detail.html', {'service': service})