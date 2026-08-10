from rest_framework import serializers
from .models import Grade
class GradeSerializer(serializers.Serializer):
    class Meta :
        model =Grade
        fields =["id","student","course","value","term","date"]