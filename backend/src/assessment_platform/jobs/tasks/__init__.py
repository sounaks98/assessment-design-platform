"""Placeholder Celery task modules.

Planned: question import, tagging, blueprint generation, paper generation, AI verification,
similarity analysis, document export, analytics.
"""

from assessment_platform.jobs.celery_app import celery_app


@celery_app.task(name="assessment_platform.ping")
def ping() -> str:
    return "pong"