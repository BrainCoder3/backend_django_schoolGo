from django.shortcuts import render
from rest_framework.decorators import api_view

from api.payment.serializers import PaymentSerializer
from .models import Payment
from rest_framework.response import Response
from rest_framework import status
# Create your views here.

@api_view(["GET"])
def payment_list(request):
    payments = Payment.objects.all()
    serializer = PaymentSerializer(payments, many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["GET"])
def get_payment_by_id(request,id):
    payment =Payment.objects.get(id=id)
    serializer = PaymentSerializer(payment)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["POST"])
def create_payment(request):
    data = request.data
    serializer = PaymentSerializer(data=data)
    if serializer.is_valid() :
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["PUT"])
def update_payment(request,id):
    payment = Payment.objects.get(id=id)
    serializer = PaymentSerializer(payment,request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(["DELETE"])
def delete_payment(request,id):
    payment =Payment.objects.get(id=id)
    payment.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)



