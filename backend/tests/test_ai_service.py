"""AI service unit tests (heuristic fallback)."""
from app.application.services.ai_service import AIReportService
from app.domain.enums import Sentiment


def test_sentiment_negative():
    result = AIReportService().analyze_sentiment("C'est un gros problème urgent")
    assert result == Sentiment.NEGATIVE


def test_sentiment_positive():
    assert AIReportService().analyze_sentiment("Merci, excellent travail") == Sentiment.POSITIVE


def test_sentiment_neutral():
    assert AIReportService().analyze_sentiment("Réunion prévue jeudi") == Sentiment.NEUTRAL


def test_summarize_empty():
    assert "No messages" in AIReportService().summarize_week([])
