from django.contrib import admin
from .models import Project
from . import models
# Register your models here.
class ProjectsAdmin(admin.ModelAdmin):
    list_display=('name','duration')

admin.site.register(Project,ProjectsAdmin)