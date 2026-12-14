from django.contrib import admin
from django.urls import path ,include
from rest_framework.routers import DefaultRouter
from .views import tpViewSet

router = DefaultRouter()
router.register(r'studentsApi', tpViewSet)

urlpatterns = [
    path('', include(router.urls)),
]