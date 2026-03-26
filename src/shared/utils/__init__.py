"""
Utility functions for common operations.
"""

import uuid
from datetime import datetime, timedelta


def generate_uuid() -> str:
    """Generate a unique UUID."""
    return str(uuid.uuid4())


def get_timestamp() -> datetime:
    """Get current timestamp."""
    return datetime.utcnow()


def get_future_timestamp(days: int = 0, hours: int = 0, minutes: int = 0) -> datetime:
    """Get future timestamp."""
    return datetime.utcnow() + timedelta(days=days, hours=hours, minutes=minutes)
