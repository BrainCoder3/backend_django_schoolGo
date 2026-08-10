from django.db import models
from django.db.models import SET_NULL

from api.professor.models import Professor
# Create your models here.

class Classroom(models.Model):
    id = models.BigAutoField(primary_key=True)
    name =models.CharField(max_length=30)
    level =models.CharField(max_length=30)
    academic_year =models.CharField(max_length=30)
    main_professor =models.ForeignKey(
        Professor,
        on_delete=models.PROTECT,
        related_name="classroom",
        

    )
