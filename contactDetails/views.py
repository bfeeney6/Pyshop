from django.shortcuts import render
from django.http import HttpResponse
from .models import Contact
# Create your views here.
def index(request):
    contacts = Contact.objects.all()
    return render(request,'contact.html', {'contacts': contacts})