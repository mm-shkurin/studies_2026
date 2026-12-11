from app.schemas.health import HealthResponse


class HealthService:
    """Probe service — no I/O yet; keeps api → services direction for later features."""

    async def check(self) -> HealthResponse:
        return HealthResponse(status="ok")
