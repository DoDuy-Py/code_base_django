"""
User ViewSet V2 - Enhanced version.
Additional features like profile completion, better validation.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

from src.apps.users.models import User
from src.apps.users.v2.serializers import (
    UserSerializerV2,
    UserCreateSerializerV2,
    UserUpdateSerializerV2,
    UserDetailSerializerV2
)
from src.apps.users.services import UserService
from src.shared.exceptions import ValidationException, ResourceNotFoundException


class UserViewSetV2(viewsets.ModelViewSet):
    """ViewSet for user management - V2 (Enhanced)."""
    
    queryset = User.objects.all()
    serializer_class = UserSerializerV2
    permission_classes = [IsAuthenticated]
    filterset_fields = ['email', 'is_active']
    search_fields = ['email', 'first_name', 'last_name']
    ordering_fields = ['created_at', 'email', 'last_login']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.service = UserService()
    
    def get_serializer_class(self):
        """Return appropriate serializer based on action."""
        if self.action == 'create':
            return UserCreateSerializerV2
        elif self.action in ['update', 'partial_update']:
            return UserUpdateSerializerV2
        elif self.action == 'retrieve':
            return UserDetailSerializerV2
        return UserSerializerV2
    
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
        """Register a new user with enhanced validation."""
        serializer = UserCreateSerializerV2(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            UserSerializerV2(user).data,
            status=status.HTTP_201_CREATED
        )
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user detailed profile."""
        serializer = UserDetailSerializerV2(request.user)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def profile_completion(self, request):
        """Check if user profile is complete."""
        user = request.user
        is_complete = bool(user.first_name and user.last_name and user.email)
        missing_fields = []
        
        if not user.first_name:
            missing_fields.append('first_name')
        if not user.last_name:
            missing_fields.append('last_name')
        if not user.email:
            missing_fields.append('email')
        
        return Response({
            'profile_complete': is_complete,
            'missing_fields': missing_fields
        })
    
    @action(detail=True, methods=['get'])
    def by_email(self, request, pk=None):
        """Get user by email - V2."""
        try:
            user = User.objects.get(email=pk)
            serializer = UserDetailSerializerV2(user)
            return Response(serializer.data)
        except User.DoesNotExist:
            return Response(
                {'error': 'NOT_FOUND', 'message': f'User with email {pk} not found'},
                status=status.HTTP_404_NOT_FOUND
            )
