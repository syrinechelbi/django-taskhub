from rest_framework import routers
from .views import ProjectViewSet, TaskViewSet, CommentViewSet, TagViewSet

router = routers.DefaultRouter()
router.register(r"projects", ProjectViewSet)
router.register(r"tasks", TaskViewSet)
router.register(r"comments", CommentViewSet)
router.register(r"tags", TagViewSet)

urlpatterns = router.urls
