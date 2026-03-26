"""
User Serializer V2 - Enhanced version.
Additional fields like profile, preferences, etc.
"""

from rest_framework import serializers
from src.shared.serializers import BaseSerializer
from src.apps.users.models import User


class UserSerializerV2(BaseSerializer):
    """User serializer V2 - Enhanced with additional info."""
    
    full_name = serializers.CharField(read_only=True)
    # V2 additions
    last_login = serializers.DateTimeField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True, source='created_at')
    profile_complete = serializers.SerializerMethodField()
    
    class Meta(BaseSerializer.Meta):
        model = User
        fields = BaseSerializer.Meta.fields + [
            'email', 'first_name', 'last_name', 'full_name',
            'is_active', 'last_login', 'date_joined', 'profile_complete'
        ]
        read_only_fields = [
            'id', 'created_at', 'updated_at', 'full_name',
            'last_login', 'date_joined', 'profile_complete'
        ]
    
    def get_profile_complete(self, obj):
        """Check if profile is complete."""
        return bool(obj.first_name and obj.last_name and obj.email)


class UserCreateSerializerV2(serializers.ModelSerializer):
    """Serializer for creating users - V2 (Enhanced validation)."""
    
    password = serializers.CharField(
        write_only=True,
        min_length=8,
        help_text="Minimum 8 characters"
    )
    password_confirm = serializers.CharField(write_only=True, min_length=8)
    
    class Meta:
        model = User
        fields = ['email', 'password', 'password_confirm', 'first_name', 'last_name']
    
    def validate(self, data):
        """Validate that passwords match."""
        if data['password'] != data.pop('password_confirm'):
            raise serializers.ValidationError("Passwords do not match")
        return data
    
    def validate_email(self, value):
        """Validate email is unique."""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("This email is already registered")
        return value
    
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class UserUpdateSerializerV2(serializers.ModelSerializer):
    """Serializer for updating users - V2 (Enhanced fields)."""
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
    
    def validate_email(self, value):
        """Ensure email is unique except for current user."""
        user = self.instance
        if User.objects.filter(email=value).exclude(id=user.id).exists():
            raise serializers.ValidationError("This email is already in use")
        return value


class UserDetailSerializerV2(UserSerializerV2):
    """Detailed user info with extra metadata - V2."""
    
    is_staff = serializers.BooleanField(read_only=True)
    is_superuser = serializers.BooleanField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)
    
    class Meta(UserSerializerV2.Meta):
        fields = UserSerializerV2.Meta.fields + ['is_staff', 'is_superuser']
