from django.shortcuts import render
from services.models import Category
# Create your views here.

def home(request):
    categories = Category.objects.filter(is_active=True)
    return render(request, 'pages/home.html', {'categories': categories})

