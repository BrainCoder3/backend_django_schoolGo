from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Course
from rest_framework.response import Response
from .serializers import CourseSerializer
from rest_framework import status
# Create your views here.

@api_view(["GET"])
def course_list(request):
    course = Course.objects.all()
    serializer = CourseSerializer(course, many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["GET"])
def get_course_by_id(request,id):
    course =Course.objects.get(id=id)
    serializer =CourseSerializer(course)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["POST"])
def create_course(request):
    data = request.data
    serializer = CourseSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT"])
def update_course(request,id):
    course =Course.objects.get(id=id)
    serializer = CourseSerializer(course,request.data)
    if serializer.is_valid() :
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["DELETE"])
def delete_course(request,id) :
    course = Course.objects.get(id=id)
    course.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

    