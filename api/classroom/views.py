from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Classroom
from .serializers import ClassroomSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework import viewsets
# Create your views here.

# @api_view(["GET"])
# def classroom_list(request) :
#     classrooms = Classroom.objects.all()
#     serializer =ClassroomSerializer(classrooms,many=True)
#     return Response(serializer.data,status=status.HTTP_200_OK)

# @api_view(["GET"])
# def get_class_by_id(request,id):
#     classroom =Classroom.objects.get(id=id)
#     serializer =ClassroomSerializer(classroom)
#     return Response(serializer.data,status=status.HTTP_200_OK)

# @api_view(["POST"])
# def create_class(request):
#     data = request.data
#     serializer = ClassroomSerializer(data=data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)
#     return Response(status=status.HTTP_400_BAD_REQUEST)

# @api_view(["PUT"])
# def update_class(request,id):
#     classroom = Classroom.objects.get(id=id)
#     serializer = ClassroomSerializer(classroom,request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     return Response(status=status.HTTP_400_BAD_REQUEST)

# @api_view(["DELETE"])
# def delete_class(request,id):
#     classroom = Classroom.objects.get(id=id)
#     classroom.delete()
#     return Response(status=status.HTTP_204_NO_CONTENT)


class ClassroomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.all()
    serializer_class =ClassroomSerializer