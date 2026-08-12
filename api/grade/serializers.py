from rest_framework import serializers

from api.student.serializers import StudentSerializer
from .models import Grade
class GradeSerializer(serializers.ModelSerializer):
    student_detail = StudentSerializer(source="student",read_only =True)
    class Meta :
        model =Grade
        fields =["id","student","student_detail","course","value","term","date"]