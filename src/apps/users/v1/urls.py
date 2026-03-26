"""
User URLs V1
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from src.apps.users.v1.views import UserViewSetV1

router = DefaultRouter()
router.register(r'', UserViewSetV1, basename='user-v1')

urlpatterns = [
    path('', include(router.urls)),
]
