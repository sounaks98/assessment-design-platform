from fastapi import APIRouter

from assessment_platform import __version__
from assessment_platform.core.config import get_settings

health_router = APIRouter(tags=["Health"])
readiness_router = APIRouter(tags=["Health"])


@health_router.get("/health")
async def health() -> dict:
    return {
        "status": "ok",
        "service": get_settings().app_name,
        "version": __version__,
        "environment": get_settings().app_env,
    }


@readiness_router.get("/ready")
async def ready() -> dict:
    # TODO: verify database, redis, and critical dependencies when wired.
    return {
        "status": "ready",
        "checks": {
            "database": "not_configured",
            "redis": "not_configured",
        },
    }