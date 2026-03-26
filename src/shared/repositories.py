"""
Base Repository Pattern Implementation.
Follows Dependency Inversion Principle (DIP) from SOLID.
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from django.db.models import QuerySet, Model


class BaseRepository(ABC):
    """Abstract base repository defining the interface for data access."""
    
    def __init__(self, model: Model):
        self.model = model
    
    @abstractmethod
    def get_by_id(self, id: Any) -> Optional[Model]:
        """Get an object by ID."""
        pass
    
    @abstractmethod
    def get_all(self) -> QuerySet:
        """Get all objects."""
        pass
    
    @abstractmethod
    def create(self, **kwargs) -> Model:
        """Create a new object."""
        pass
    
    @abstractmethod
    def update(self, id: Any, **kwargs) -> Model:
        """Update an existing object."""
        pass
    
    @abstractmethod
    def delete(self, id: Any) -> bool:
        """Delete an object."""
        pass
    
    @abstractmethod
    def filter(self, **kwargs) -> QuerySet:
        """Filter objects by criteria."""
        pass


class Repository(BaseRepository):
    """Generic repository implementation for Django models."""
    
    def get_by_id(self, id: Any) -> Optional[Model]:
        """Get an object by ID."""
        try:
            return self.model.objects.get(pk=id)
        except self.model.DoesNotExist:
            return None
    
    def get_all(self) -> QuerySet:
        """Get all objects."""
        return self.model.objects.all()
    
    def create(self, **kwargs) -> Model:
        """Create a new object."""
        instance = self.model(**kwargs)
        instance.save()
        return instance
    
    def update(self, id: Any, **kwargs) -> Model:
        """Update an existing object."""
        instance = self.get_by_id(id)
        if instance:
            for key, value in kwargs.items():
                setattr(instance, key, value)
            instance.save()
        return instance
    
    def delete(self, id: Any) -> bool:
        """Delete an object."""
        try:
            self.model.objects.filter(pk=id).delete()
            return True
        except Exception:
            return False
    
    def filter(self, **kwargs) -> QuerySet:
        """Filter objects by criteria."""
        return self.model.objects.filter(**kwargs)
    
    def exists(self, **kwargs) -> bool:
        """Check if object exists."""
        return self.model.objects.filter(**kwargs).exists()
    
    def count(self, **kwargs) -> int:
        """Count objects."""
        return self.model.objects.filter(**kwargs).count()
