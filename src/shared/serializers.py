"""
Base Serializer for API responses.
Follows the Dependency Inversion Principle.
"""

from rest_framework import serializers


class BaseSerializer(serializers.Serializer):
    """Base serializer with common fields and methods."""
    
    id = serializers.CharField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    
    class Meta:
        fields = ['id', 'created_at', 'updated_at']
