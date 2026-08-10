from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Subject
from rest_framework.response import Response
from .serializers import SubjectSerializer
from rest_framework import status

from rest_framework import viewsets
# Create your views here.

# @api_view(["GET"])
# def subject_list(request):
#     subject = Subject.objects.all()
#     serializer = SubjectSerializer(subject, many=True)
#     return Response(serializer.data,status=status.HTTP_200_OK)

# @api_view(["GET"])
# def get_subject_by_id(request,id):
#     subject =Subject.objects.get(id=id)
#     serializer =SubjectSerializer(subject)
#     return Response(serializer.data,status=status.HTTP_200_OK)

# @api_view(["POST"])
# def create_subject(request):
#     data = request.data
#     serializer = SubjectSerializer(data=data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)
#     return Response(status=status.HTTP_400_BAD_REQUEST)


# @api_view(["PUT"])
# def update_subject(request,id):
#     subject =Subject.objects.get(id=id)
#     serializer = SubjectSerializer(subject,request.data)
#     if serializer.is_valid() :
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     return Response(status=status.HTTP_400_BAD_REQUEST)

# @api_view(["DELETE"])
# def delete_subject(request,id) :
#     subject = Subject.objects.get(id=id)
#     subject.delete()
#     return Response(status=status.HTTP_204_NO_CONTENT)

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    
