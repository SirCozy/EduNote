from rest_framework import routers
from .views import LessonNoteViewSet

router = routers.DefaultRouter()
router.register(r'notes', LessonNoteViewSet)

urlpatterns = router.urls
