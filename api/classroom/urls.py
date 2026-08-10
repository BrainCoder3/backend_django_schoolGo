from django.urls import path
from . import views

urlpatterns =[
    path("",views.classroom_list),
    path("<int:id>/",views.get_class_by_id),
    path("create_class/",views.create_class),
    path("update_class/",views.update_class),
    path("delete_class/",views.delete_class)
]