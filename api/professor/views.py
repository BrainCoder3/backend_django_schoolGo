from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from .models import Professor
from .serializers import ProfessorSerializer
from rest_framework.response import Response
from rest_framework import status
@api_view(["GET"])
def professor_list(request):
    professors=Professor.objects.all()
    serializer = ProfessorSerializer(professors, many=True)

    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["GET"])
def get_professor_by_id(request,id):
    professor = Professor.objects.get(id=id)
    serializer = ProfessorSerializer(professor)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["POST"])
def create_professor(request):
    data = request.data
    serializer = ProfessorSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["PUT"])
def update_professor(request,id):
    professor = Professor.objects.get(id=id)
    serializer = ProfessorSerializer(professor,request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["DELETE"])
def delete_user(request,id):
    professor = Professor.objects.get(id=id)
    professor.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)