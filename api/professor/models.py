from django.db import models
from django.conf import settings
# Create your models here.
class Professor(models.Model):
    id = models.BigAutoField(primary_key=True)
    user =models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="professor"

    )
    employee_number =models.CharField(max_length=30,unique=True)
    hire_date =models.DateField()
    specialty =models.CharField(max_length=30)
    phone =models.CharField(max_length=30)
