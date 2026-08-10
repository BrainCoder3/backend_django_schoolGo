from django.urls import path
from . import views

urlpatterns =[
    path("",views.course_list),
    path("<int:id>/",views.get_course_by_id),
    path("create_course/",views.create_course),
    path("update_course/<int:id>/",views.update_course),
    path("delete_course/<int:id>/",views.delete_course)
]