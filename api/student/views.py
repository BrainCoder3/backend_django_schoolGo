from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Student
from rest_framework.response import Response
from .serializers import StudentSerializer
from rest_framework import status
# Create your views here.

@api_view(["GET"])
def student_list(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["GET"])
def get_student_by_id(request,id):
    student =Student.objects.get(id=id)
    serializer =StudentSerializer(student)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["POST"])
def create_student(request):
    data = request.data
    serializer = StudentSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT"])
def update_student(request,id):
    student =Student.objects.get(id=id)
    serializer = StudentSerializer(student,request.data)
    if serializer.is_valid() :
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["DELETE"])
def delete_student(request,id) :
    student = Student.objects.get(id=id)
    student.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

    