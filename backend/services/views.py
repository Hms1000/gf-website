from django.http import HttpResponse
# Create your views here.
def home():
    return HttpResponse("Hello, World!")