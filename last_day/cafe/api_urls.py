from rest_framework.routers import DefaultRouter

from .api_views import ExpenseViewSet, MenuItemViewSet, OrderViewSet, ReservationViewSet

router = DefaultRouter()
router.register("menu-items", MenuItemViewSet)
router.register("reservations", ReservationViewSet)
router.register("expenses", ExpenseViewSet)
router.register("bills", OrderViewSet)

urlpatterns = router.urls
