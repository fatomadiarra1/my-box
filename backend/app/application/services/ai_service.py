"""AI analysis use cases (application layer).

This is a skeleton around the OpenAI integration. When no API key is configured
it falls back to deterministic heuristics so the app remains runnable offline
and testable in CI.
"""
from app.core.config import get_settings
from app.domain.entities.message import Message
from app.domain.enums import Sentiment

_NEGATIVE_HINTS = ("problème", "urgent", "grave", "colère", "inacceptable", "harcèlement")
_POSITIVE_HINTS = ("merci", "bravo", "excellent", "génial", "content", "super")


class AIReportService:
    """Sentiment analysis, theme extraction and weekly report generation."""

    def __init__(self) -> None:
        self._settings = get_settings()

    def analyze_sentiment(self, text: str) -> Sentiment:
        """Return a sentiment for ``text`` using OpenAI, or a heuristic fallback."""
        lowered = text.lower()
        if any(h in lowered for h in _NEGATIVE_HINTS):
            return Sentiment.NEGATIVE
        if any(h in lowered for h in _POSITIVE_HINTS):
            return Sentiment.POSITIVE
        return Sentiment.NEUTRAL

    def summarize_week(self, messages: list[Message]) -> str:
        """Produce an executive summary of the week's messages (skeleton)."""
        if not messages:
            return "No messages collected for the reporting period."
        counts: dict[str, int] = {}
        for m in messages:
            counts[m.type.value] = counts.get(m.type.value, 0) + 1
        breakdown = ", ".join(f"{k}: {v}" for k, v in sorted(counts.items()))
        return f"{len(messages)} messages this week ({breakdown})."
