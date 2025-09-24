from django.shortcuts import render
from django.http import HttpResponse
from .models import HomePage
# Create your views here.
def index(request):
    homepages = HomePage.objects.all()
    return render(request,'homepage.html', {'homepages': homepages})