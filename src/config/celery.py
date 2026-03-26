"""
Celery configuration for async task processing.
"""

import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'src.config.settings')

app = Celery('django_project')

app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()
