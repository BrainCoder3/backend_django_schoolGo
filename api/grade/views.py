from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Grade
from rest_framework.response import Response
from .serializers import GradeSerializer

from rest_framework import status
# Create your views here.

@api_view(["GET"])
def grade_list(request):
    grade = Grade.objects.all()
    serializer = GradeSerializer(grade, many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["GET"])
def get_grade_by_id(request,id):
    grade =Grade.objects.get(id=id)
    serializer =GradeSerializer(grade)
    return Response(serializer.date,status=status.HTTP_200_OK)

@api_view(["POST"])
def create_grade(request):
    data = request.data
    serializer = GradeSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT"])
def update_grade(request,id):
    grade =Grade.objects.get(id=id)
    serializer = GradeSerializer(grade,request.data)
    if serializer.is_valid() :
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["DELETE"])
def delete_grade(request,id) :
    grade = Grade.objects.get(id=id)
    grade.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

    