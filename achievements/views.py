from django.shortcuts import render
from .models import Achievements
# Create your views here.
def index(request):
    achievements = Achievements.objects.all()
    return render(request, 'achievements.html', {'achievements':achievements})