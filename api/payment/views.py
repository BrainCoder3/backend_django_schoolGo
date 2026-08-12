from rest_framework import viewsets
from .models import Payment
from .serializers import PaymentSerializer
from .permissions import CanSeePaymentOrNot


class PaymentViewSet(viewsets.ModelViewSet):
    def get_queryset(self):
        user = self.request.user
        if user.role == "student" :
            return Payment.objects.filter(student__user = user)
        return Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [CanSeePaymentOrNot]
