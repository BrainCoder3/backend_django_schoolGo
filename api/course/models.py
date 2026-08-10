from django.db import models

from api.subject.models import Subject
from api.professor.models import Professor
# Create your models here.
class Course(models.Model):
    id = models.BigAutoField(primary_key=True)
    subject= models.ForeignKey(Subject,on_delete=models.SET_NULL,related_name="subject",null=True)
    professor = models.ForeignKey(Professor,on_delete=models.SET_NULL,related_name="professor",null=True)
    academic_year = models.CharField(max_length=30)
