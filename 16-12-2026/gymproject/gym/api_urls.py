from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .api_views import GymMemberViewSet

router = DefaultRouter()
router.register(r"gym-members", GymMemberViewSet, basename="gym-member")

urlpatterns = [
    path("", include(router.urls)),
]