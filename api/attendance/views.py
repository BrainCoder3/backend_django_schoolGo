from django.shortcuts import render
from rest_framework.decorators import api_view

from api.attendance.permissions import CanSeeAttendanceOrNot
from .models import Attendance
from rest_framework.response import Response
from .serializers import AttendanceSerializer
from rest_framework import status
from rest_framework import viewsets
# Create your views here.

# @api_view(["GET"])
# def attendance_list(request):
#     attendance = Attendance.objects.all()
#     serializer = AttendanceSerializer(attendance, many=True)
#     return Response(serializer.data,status=status.HTTP_200_OK)

# @api_view(["GET"])
# def get_attendance_by_id(request,id):
#     attendance =Attendance.objects.get(id=id)
#     serializer =AttendanceSerializer(attendance)
#     return Response(serializer.date,status=status.HTTP_200_OK)

# @api_view(["POST"])
# def create_attendance(request):
#     data = request.data
#     serializer = AttendanceSerializer(data=data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)
#     return Response(status=status.HTTP_400_BAD_REQUEST)


# @api_view(["PUT"])
# def update_attendance(request,id):
#     attendance =Attendance.objects.get(id=id)
#     serializer = AttendanceSerializer(attendance,request.data)
#     if serializer.is_valid() :
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     return Response(status=status.HTTP_400_BAD_REQUEST)

# @api_view(["DELETE"])
# def delete_attendance(request,id) :
#     attendance = Attendance.objects.get(id=id)
#     attendance.delete()
#     return Response(status=status.HTTP_204_NO_CONTENT)

class AttendanceViewSet(viewsets.ModelViewSet):
    def get_queryset(self):
        user = self.request.user
        if user.role == "student" :
            return Attendance.objects.filter(student__user =user)
        return Attendance.objects.all()
    serializer_class =AttendanceSerializer
    permission_classes = [CanSeeAttendanceOrNot]