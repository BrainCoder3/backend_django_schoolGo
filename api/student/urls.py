from django.urls import path
from . import views

urlpatterns =[
    path("",views.student_list),
    path("<int:id>/",views.get_student_by_id),
    path("create_student/",views.create_student),
    path("update_student/<int:id>/",views.update_student),
    path("delete_student/<int:id>/",views.delete_student)
]