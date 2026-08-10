from rest_framework import serializers
from .models import Student
class StudentSerializer(serializers.ModelSerializer):
    class Meta :
        model = Student
        fields =["id","student_number","date_of_birth","enrollment_date","parent_name","parent_phone","address","user","classroom"]