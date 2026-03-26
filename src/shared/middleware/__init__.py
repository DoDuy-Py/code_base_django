"""
Middleware for exception handling.
"""

import logging
from django.http import JsonResponse
from src.shared.exceptions import ApplicationException

logger = logging.getLogger(__name__)


class ExceptionHandlerMiddleware:
    """Middleware to handle application exceptions at request level."""
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        try:
            response = self.get_response(request)
            return response
        except ApplicationException as e:
            logger.warning(f'Application exception: {e.code} - {e.message}')
            return JsonResponse(
                {
                    'error': True,
                    'code': e.code,
                    'message': e.message,
                },
                status=e.status_code
            )
        except Exception as e:
            logger.exception('Unhandled exception in middleware')
            return JsonResponse(
                {
                    'error': True,
                    'code': 'INTERNAL_SERVER_ERROR',
                    'message': 'An unexpected error occurred',
                },
                status=500
            )
