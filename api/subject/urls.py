from django.urls import path
from . import views

urlpatterns =[
    path("",views.subject_list),
    path("<int:id>/",views.get_subject_by_id),
    path("create_subject/",views.create_subject),
    path("update_subject/<int:id>/",views.update_subject),
    path("delete_subject/<int:id>/",views.delete_subject)
]