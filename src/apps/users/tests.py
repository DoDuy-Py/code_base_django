"""
Tests for User model.
"""

import pytest
from django.test import TestCase
from src.apps.users.models import User
from src.apps.users.factories import UserFactory


class UserModelTestCase(TestCase):
    """Test cases for User model."""
    
    def test_create_user(self):
        """Test creating a user."""
        user = User.objects.create_user(
            email='test@example.com',
            password='testpass123',
            first_name='John',
            last_name='Doe'
        )
        assert user.email == 'test@example.com'
        assert user.check_password('testpass123')
        assert user.full_name == 'John Doe'
    
    def test_create_superuser(self):
        """Test creating a superuser."""
        user = User.objects.create_superuser(
            email='admin@example.com',
            password='testpass123'
        )
        assert user.is_superuser
        assert user.is_staff
    
    def test_user_str(self):
        """Test user string representation."""
        user = UserFactory(email='test@example.com')
        assert str(user) == 'test@example.com'
