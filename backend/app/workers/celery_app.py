"""Celery application and periodic task registration."""
from celery import Celery

from app.core.config import get_settings

settings = get_settings()

celery_app = Celery(
    "my_box",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
    include=["app.workers.tasks"],
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
    beat_schedule={
        "weekly-ai-report": {
            "task": "app.workers.tasks.generate_weekly_report",
            # Every Monday at 06:00 UTC.
            "schedule": 60 * 60 * 24 * 7,
        }
    },
)
