from django.db import models

from api.student.models import Student
from api.course.models import Course

# Create your models here.
class Attendance(models.Model):
    id = models.BigAutoField(primary_key=True)
    student =models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="student_attendance"
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="course"

    )
    date = models.DateField()
    present =models.BooleanField()
    justified=models.BooleanField()