from django.db import models

# Create your models here.

# Create your models here.
class Contact(models.Model):
    type = models.CharField(max_length = 255)
    link = models.CharField(max_length = 255)