"""
Custom exception handler for DRF.
Returns consistent error responses across the API.
"""

from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
import logging

from src.shared.exceptions import ApplicationException

logger = logging.getLogger(__name__)


def exception_handler(exc, context):
    """
    Custom exception handler that wraps DRF's default exception handler.
    """
    # Handle custom application exceptions
    if isinstance(exc, ApplicationException):
        return Response(
            {
                'error': True,
                'code': exc.code,
                'message': exc.message,
            },
            status=exc.status_code
        )
    
    # Handle DRF exceptions
    response = exception_handler(exc, context)
    
    if response is not None:
        return Response(
            {
                'error': True,
                'code': 'VALIDATION_ERROR',
                'message': response.data if isinstance(response.data, str) else str(response.data),
            },
            status=response.status_code
        )
    
    # Handle unhandled exceptions
    logger.exception('Unhandled exception: %s', exc)
    return Response(
        {
            'error': True,
            'code': 'INTERNAL_SERVER_ERROR',
            'message': 'An unexpected error occurred',
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR
    )
