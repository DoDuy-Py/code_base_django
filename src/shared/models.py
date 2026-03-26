"""
Base models for all applications.
Provides common fields and timestamps.
"""

from django.db import models
from django.utils import timezone


class TimestampedModel(models.Model):
    """Base model with created_at and updated_at timestamps."""
    
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True
        ordering = ['-created_at']


class UUIDModel(TimestampedModel):
    """Base model with UUID primary key and timestamps."""
    
    id = models.CharField(
        max_length=36,
        primary_key=True,
        unique=True,
        db_index=True,
        editable=False
    )
    
    def save(self, *args, **kwargs):
        if not self.id:
            from src.shared.utils import generate_uuid
            self.id = generate_uuid()
        super().save(*args, **kwargs)
    
    class Meta:
        abstract = True
