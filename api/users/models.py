from django.db import models
from django.contrib.auth.models import AbstractUser# Create your models here.
class User(AbstractUser) :
    class Role(models.TextChoices):
        STUDENT = "student","student"
        PROFESSOR ="professor","professor"
    role = models.CharField(
        choices=Role.choices,
        default=Role.STUDENT,
        max_length=30
    )
    def __str__(self):
        return f"{self.get_full_name()}--{self.role}"
