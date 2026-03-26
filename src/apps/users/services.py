"""
User service.
Contains all business logic for user operations.
"""

from typing import Optional, Dict, List
from src.shared.services import Service
from src.shared.exceptions import ValidationException, ResourceNotFoundException
from src.apps.users.repositories import UserRepository
from src.apps.users.models import User


class UserService(Service):
    """Service for user business logic."""
    
    def __init__(self):
        self.repository = UserRepository()
    
    def create_user(self, email: str, password: str, first_name: str, last_name: str) -> Dict:
        """Create a new user with validation."""
        # Validate email doesn't already exist
        if self.repository.email_exists(email):
            raise ValidationException(f'User with email {email} already exists')
        
        # Create user
        user = self.repository.create(
            email=email,
            first_name=first_name,
            last_name=last_name
        )
        user.set_password(password)
        user.save()
        
        return self._serialize(user)
    
    def get_user_by_email(self, email: str) -> Optional[Dict]:
        """Get user by email."""
        user = self.repository.get_by_email(email)
        if not user:
            raise ResourceNotFoundException(f'User with email {email} not found')
        return self._serialize(user)
    
    def _serialize(self, user: User) -> Dict:
        """Serialize user object to dictionary."""
        return {
            'id': user.id,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'full_name': user.full_name,
            'is_active': user.is_active,
            'created_at': user.created_at,
            'updated_at': user.updated_at,
        }
