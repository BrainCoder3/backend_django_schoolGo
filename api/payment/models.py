from django.db import models

from api.student.models import Student

# Create your models here.
class Payment(models.Model):
    class Status(models.TextChoices):
        PAID = "paid","paid"
        PENDING ="pending","pending"
        LATE ="late","late"
    id=models.BigAutoField(primary_key=True)
    student =models.ForeignKey(Student,on_delete=models.CASCADE,related_name="student_payment")
    amount =models.DecimalField(max_digits=6,decimal_places=2)
    date =models.DateField()
    description =models.CharField(max_length=100)
    status = models.CharField(choices=Status,default=Status.PENDING,max_length=30)

    def __str__(self):
        return f"{self.student} -- {self.status}"
