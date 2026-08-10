from django.db import models

from django.conf import settings

from api.classroom.models import Classroom

# Create your models here.
class Student(models.Model):
    id =models.BigAutoField(primary_key=True)
    user =models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="student"
    )
    student_number =models.CharField(unique=True,max_length=30)
    date_of_birth =models.DateField()
    classroom =models.ForeignKey(
        Classroom,
        on_delete=models.PROTECT,
        related_name="classrooms"
    )
    enrollment_date =models.DateField()
    parent_name=models.CharField(max_length=30)
    parent_phone =models.CharField(max_length=30)
    address =models.CharField(max_length=30)
    
