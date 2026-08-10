# Ancien CRUD écrit à la main, gardé en référence :
#
# @api_view(["GET"])
# def user_list(request):
#     users = User.objects.all()
#     serializer= UserSerializer(users,many=True)
#     return Response(serializer.data)
#
# @api_view(["GET"])
# def user_get_by_id(request,id):
#     user = User.objects.get(id = id)
#     serializer = UserSerializer(user)
#     return Response(serializer.data)
#
# @api_view(["POST"])
# def create_user(request):
#     data = request.data
#     serializer = UserSerializer(data =data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)
#     return Response(serializer.errors,status =status.HTTP_400_BAD_REQUEST)
#
# @api_view(["PUT"])
# def update_user(request,id):
#     user = User.objects.get(id=id)
#     serializer = UserSerializer(user,request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
# @api_view(["DELETE"])
# def delete_user(request,id):
#     user = User.objects.get(id=id)
#     user.delete()
#     return Response(status=status.HTTP_204_NO_CONTENT)

from rest_framework import viewsets
from .serializers import UserSerializer
from .models import User


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer