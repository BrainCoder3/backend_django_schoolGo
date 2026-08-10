from django.urls import path
from . import views
urlpatterns=[
    path("",views.professor_list),
    path("<int:id>/",views.get_professor_by_id),
    path("create_professor/",views.create_professor),
    path("update_professor/<int:id>/",views.update_professor),
    path("delete_professor/<int:id>/",views.delete_user)
]