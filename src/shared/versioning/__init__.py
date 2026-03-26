"""
API Versioning Strategy
Support multiple API versions simultaneously
"""

from rest_framework.versioning import AcceptHeaderVersioning, URLPathVersioning


class CustomAPIVersioning(AcceptHeaderVersioning):
    """Custom versioning scheme using Accept header and URL path."""
    
    valid_versions = ['v1', 'v2', 'v3']
    version_param = 'version'
    default_version = 'v1'


class URLVersioning(URLPathVersioning):
    """URL-based versioning."""
    
    valid_versions = ['v1', 'v2', 'v3']
    version_param = 'version'
    default_version = 'v1'
