"""
User URLs V2
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from src.apps.users.v2.views import UserViewSetV2

router = DefaultRouter()
router.register(r'', UserViewSetV2, basename='user-v2')

urlpatterns = [
    path('', include(router.urls)),
]
