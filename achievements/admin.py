from django.contrib import admin
from .models import Achievements


# Register your models here.
class AchievementsAdmin(admin.ModelAdmin):
    list_display = ('title','description')


admin.site.register(Achievements, AchievementsAdmin)
from django.contrib import admin

# Register your models here.
