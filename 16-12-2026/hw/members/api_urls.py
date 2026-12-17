from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .api_views import MemberViewSet, MembershipPlanViewSet

router = DefaultRouter()
router.register(r"plans", MembershipPlanViewSet, basename="plan")
router.register(r"members", MemberViewSet, basename="member")

urlpatterns = [
    path("", include(router.urls)),
]