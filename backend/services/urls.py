from django.urls import path, include
from .models import ServiceType, Category
from .views import service_list, service_detail

app_name = 'services'

urlpatterns = [
    path('', service_list, name='list'),
    path('<slug:slug>/', service_detail, name='detail'),
]