"""
User ViewSet V1 - Initial version.
Basic CRUD operations.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

from src.apps.users.models import User
from src.apps.users.v1.serializers import (
    UserSerializerV1,
    UserCreateSerializerV1,
    UserUpdateSerializerV1
)
from src.apps.users.services import UserService
from src.shared.exceptions import ValidationException, ResourceNotFoundException


class UserViewSetV1(viewsets.ModelViewSet):
    """ViewSet for user management - V1."""
    
    queryset = User.objects.all()
    serializer_class = UserSerializerV1
    permission_classes = [IsAuthenticated]
    filterset_fields = ['email', 'is_active']
    search_fields = ['email', 'first_name', 'last_name']
    ordering_fields = ['created_at', 'email']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.service = UserService()
    
    def get_serializer_class(self):
        """Return appropriate serializer based on action."""
        if self.action == 'create':
            return UserCreateSerializerV1
        elif self.action in ['update', 'partial_update']:
            return UserUpdateSerializerV1
        return UserSerializerV1
    
    def get_permissions(self):
        """Set permissions based on action."""
        if self.action in ['create', 'register']:
            return [AllowAny()]
        return super().get_permissions()
    
    def create(self, request, *args, **kwargs):
        """Create a new user."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def register(self, request):
        """Register a new user."""
        serializer = UserCreateSerializerV1(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            UserSerializerV1(user).data,
            status=status.HTTP_201_CREATED
        )
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user profile."""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
