from django.urls import path
from .views import SubjectViewSet
from rest_framework.routers import DefaultRouter
# urlpatterns =[
#     path("",views.subject_list),
#     path("<int:id>/",views.get_subject_by_id),
#     path("create_subject/",views.create_subject),
#     path("update_subject/<int:id>/",views.update_subject),
#     path("delete_subject/<int:id>/",views.delete_subject)
# ]

router = DefaultRouter()
router.register("",SubjectViewSet,basename="subject")
urlpatterns = router.urls