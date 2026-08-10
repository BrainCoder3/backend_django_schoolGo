from django.urls import path
from . import views

urlpatterns =[
    path("",views.grade_list),
    path("<int:id>/",views.get_grade_by_id),
    path("create_grade/",views.create_grade),
    path("update_grade/<int:id>/",views.update_grade),
    path("delete_grade/<int:id>/",views.delete_grade)

]