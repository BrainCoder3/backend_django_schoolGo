from rest_framework.routers import DefaultRouter
from .views import ProfessorViewSet

router = DefaultRouter()
router.register("", ProfessorViewSet, basename="professor")

urlpatterns = router.urls