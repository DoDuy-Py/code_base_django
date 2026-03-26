"""
Base Service Pattern Implementation.
Follows Single Responsibility Principle (SRP) from SOLID.
Contains business logic separated from data access and presentation.
"""

from abc import ABC, abstractmethod
from typing import Any, Optional, List, Dict
from src.shared.repositories import BaseRepository


class BaseService(ABC):
    """Abstract base service defining the interface for business logic."""
    
    def __init__(self, repository: BaseRepository):
        self.repository = repository
    
    @abstractmethod
    def get_by_id(self, id: Any) -> Optional[Dict]:
        """Get an object by ID."""
        pass
    
    @abstractmethod
    def get_all(self) -> List[Dict]:
        """Get all objects."""
        pass
    
    @abstractmethod
    def create(self, **data) -> Dict:
        """Create a new object."""
        pass
    
    @abstractmethod
    def update(self, id: Any, **data) -> Dict:
        """Update an existing object."""
        pass
    
    @abstractmethod
    def delete(self, id: Any) -> bool:
        """Delete an object."""
        pass


class Service(BaseService):
    """Generic service implementation."""
    
    def get_by_id(self, id: Any) -> Optional[Dict]:
        """Get an object by ID."""
        obj = self.repository.get_by_id(id)
        if obj:
            return self._serialize(obj)
        return None
    
    def get_all(self) -> List[Dict]:
        """Get all objects."""
        objects = self.repository.get_all()
        return [self._serialize(obj) for obj in objects]
    
    def create(self, **data) -> Dict:
        """Create a new object."""
        obj = self.repository.create(**data)
        return self._serialize(obj)
    
    def update(self, id: Any, **data) -> Dict:
        """Update an existing object."""
        obj = self.repository.update(id, **data)
        return self._serialize(obj)
    
    def delete(self, id: Any) -> bool:
        """Delete an object."""
        return self.repository.delete(id)
    
    def _serialize(self, obj) -> Dict:
        """Convert object to dictionary. Override in subclasses."""
        return {
            'id': getattr(obj, 'id', None),
        }
