from __future__ import annotations

import os

from celery import Celery

from app.config import settings


def _broker_url() -> str:
    # Prefer env/config, but keep a safe default for local usage.
    return os.getenv("CELERY_BROKER_URL", getattr(settings, "CELERY_BROKER_URL", "redis://localhost:6379/0"))


def _result_backend() -> str:
    return os.getenv("CELERY_RESULT_BACKEND", getattr(settings, "CELERY_RESULT_BACKEND", "redis://localhost:6379/0"))


celery_app = Celery(
    "app.tasks",
    broker=_broker_url(),
    backend=_result_backend(),
)

# Keep config minimal; add more when background jobs are implemented.
celery_app.conf.update(
    task_track_started=True,
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
)


@celery_app.task(name="app.tasks.noop")
def noop() -> str:
    """No-op task so celery worker can start without errors."""
    return "ok"

