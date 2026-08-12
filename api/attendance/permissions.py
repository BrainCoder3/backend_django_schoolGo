from rest_framework import permissions

class CanSeeAttendanceOrNot(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS :
            return True
        return request.user.role == "professor"

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS :
            if obj.student.user == request.user :
                return True
            return request.user.role == "professor"
        return request.user.role == "professor"


        

