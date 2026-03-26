"""
Test factories for User model.
"""

import factory
from src.apps.users.models import User


class UserFactory(factory.django.DjangoModelFactory):
    """Factory for creating test users."""
    
    class Meta:
        model = User
    
    email = factory.Faker('email')
    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    is_active = True
    
    @classmethod
    def create(cls, **kwargs):
        """Override create to handle password."""
        if 'password' not in kwargs:
            kwargs['password'] = 'testpass123'
        return super().create(**kwargs)
