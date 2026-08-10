from django.db import models

from api.course.models import Course
from api.student.models import Student

# Create your models here.
class Grade(models.Model):
    id = models.BigAutoField(primary_key=True)
    student =models.ForeignKey(Student,on_delete=models.SET_NULL,related_name="student_grade",null=True)
    course =models.ForeignKey(Course,on_delete=models.SET_NULL,related_name="courses",null=True)
    value =models.DecimalField(max_digits=6,decimal_places=2)
    term =models.CharField(max_length=30)
    date = models.DateField()