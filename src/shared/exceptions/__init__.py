"""
Custom exceptions for the application.
Follows the Single Responsibility Principle - each exception has one clear purpose.
"""


class ApplicationException(Exception):
    """Base exception for all application exceptions."""
    
    def __init__(self, message: str, code: str = None, status_code: int = 400):
        self.message = message
        self.code = code or self.__class__.__name__
        self.status_code = status_code
        super().__init__(self.message)


class ValidationException(ApplicationException):
    """Raised when validation fails."""
    
    def __init__(self, message: str, code: str = 'VALIDATION_ERROR', status_code: int = 400):
        super().__init__(message, code, status_code)


class ResourceNotFoundException(ApplicationException):
    """Raised when a requested resource is not found."""
    
    def __init__(self, message: str, code: str = 'NOT_FOUND', status_code: int = 404):
        super().__init__(message, code, status_code)


class UnauthorizedException(ApplicationException):
    """Raised when user is not authorized."""
    
    def __init__(self, message: str = 'Unauthorized', code: str = 'UNAUTHORIZED', status_code: int = 401):
        super().__init__(message, code, status_code)


class PermissionDeniedException(ApplicationException):
    """Raised when user doesn't have permission."""
    
    def __init__(self, message: str = 'Permission denied', code: str = 'PERMISSION_DENIED', status_code: int = 403):
        super().__init__(message, code, status_code)


class ConflictException(ApplicationException):
    """Raised when there's a conflict (e.g., duplicate resource)."""
    
    def __init__(self, message: str, code: str = 'CONFLICT', status_code: int = 409):
        super().__init__(message, code, status_code)


class ServerException(ApplicationException):
    """Raised when there's a server error."""
    
    def __init__(self, message: str, code: str = 'INTERNAL_SERVER_ERROR', status_code: int = 500):
        super().__init__(message, code, status_code)
