"""
API URLs configuration.
Supports multiple versions (v1, v2, etc.)
"""

from django.urls import path, include

# API v1
v1_patterns = [
    path('users/', include('src.apps.users.v1.urls')),
    # path('products/', include('src.apps.products.v1.urls')),
]

# API v2
v2_patterns = [
    path('users/', include('src.apps.users.v2.urls')),
    # path('products/', include('src.apps.products.v2.urls')),
]

urlpatterns = [
    path('v1/', include(v1_patterns)),
    path('v2/', include(v2_patterns)),
]
