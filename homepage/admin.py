from django.contrib import admin
from .models import HomePage


# Register your models here.
class HomePageAdmin(admin.ModelAdmin):
    list_display = ('name','age')


admin.site.register(HomePage, HomePageAdmin)
from django.contrib import admin

# Register your models here.
