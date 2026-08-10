from django.urls import path
from .views import ClassroomViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("",ClassroomViewSet,basename="classroom")

urlpatterns=router.urls

# urlpatterns =[
#     path("",views.classroom_list),
#     path("<int:id>/",views.get_class_by_id),
#     path("create_class/",views.create_class),
#     path("update_class/",views.update_class),
#     path("delete_class/",views.delete_class)
# ]