from django.urls import path
from . import views

urlpatterns =[
    path("",views.attendance_list),
    path("<int:id>/",views.get_attendance_by_id),
    path("create_class/",views.create_attendance),
    path("update_class/",views.update_attendance),
    path("delete_class/",views.delete_attendance)
]