from rest_framework import viewsets
from .models import Grade
from .serializers import GradeSerializer
from .permissions import IsProfessorOrReadOwnGrade

class GradeViewSet(viewsets.ModelViewSet):
    
    def get_queryset(self):
        user = self.request.user
        if user.role == "student" :
            return Grade.objects.filter(student__user = user).select_related("student","course")
        return Grade.objects.all().select_related("student","course")


    
    serializer_class = GradeSerializer
    permission_classes =[IsProfessorOrReadOwnGrade]
    filterset_fields =["student","course","term"]