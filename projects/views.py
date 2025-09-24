from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from .models import Project
# Create your views here.
def index(request):
    projects = Project.objects.all()
    return render(request,'index.html',{'projects':projects})


def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    return render(request, 'projectDetails.html', {'project': project})