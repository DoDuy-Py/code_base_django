"""
User repository.
Handles all database operations for User model.
"""

from src.shared.repositories import Repository
from src.apps.users.models import User


class UserRepository(Repository):
    """Repository for User model operations."""
    
    def __init__(self):
        super().__init__(User)
    
    def get_by_email(self, email: str):
        """Get user by email."""
        return self.filter(email=email).first()
    
    def email_exists(self, email: str) -> bool:
        """Check if email exists."""
        return self.exists(email=email)
