"""
User Serializer V1 - Initial version.
Basic fields for user.
"""

from rest_framework import serializers
from src.shared.serializers import BaseSerializer
from src.apps.users.models import User


class UserSerializerV1(BaseSerializer):
    """User serializer V1 - Basic info."""
    
    full_name = serializers.CharField(read_only=True)
    
    class Meta(BaseSerializer.Meta):
        model = User
        fields = BaseSerializer.Meta.fields + [
            'email', 'first_name', 'last_name', 'full_name', 'is_active'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'full_name']


class UserCreateSerializerV1(serializers.ModelSerializer):
    """Serializer for creating users - V1."""
    
    password = serializers.CharField(write_only=True, min_length=8)
    
    class Meta:
        model = User
        fields = ['email', 'password', 'first_name', 'last_name']
    
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class UserUpdateSerializerV1(serializers.ModelSerializer):
    """Serializer for updating users - V1."""
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
