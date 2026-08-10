from django.db import models

# Create your models here.
class Subject(models.Model):
    
    name =models.CharField(max_length=30)
    code =models.CharField(max_length=30,blank=True)
    