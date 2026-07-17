"""Health / readiness endpoints."""
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health", summary="Liveness probe")
def health() -> dict[str, str]:
    """Return a simple liveness signal."""
    return {"status": "ok"}
