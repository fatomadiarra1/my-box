"""Background tasks (Celery).

The weekly report task is a skeleton: it wires the schedule and the AI service
call site. Real aggregation queries and email/PDF generation are added in a
later phase.
"""
from app.application.services.ai_service import AIReportService
from app.workers.celery_app import celery_app


@celery_app.task(name="app.workers.tasks.generate_weekly_report")
def generate_weekly_report() -> dict[str, str]:
    """Generate the weekly AI report and persist/notify (skeleton)."""
    service = AIReportService()
    summary = service.summarize_week(messages=[])
    return {"status": "generated", "summary": summary}
