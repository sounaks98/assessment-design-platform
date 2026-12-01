from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from assessment_platform.api.routes import (
    administration,
    ai,
    analytics,
    answer_keys,
    auth,
    blueprints,
    board_profiles,
    connectors,
    curriculum,
    papers,
    quality,
    questions,
    solutions,
    workflow,
)
from assessment_platform.core.config import get_settings
from assessment_platform.core.exceptions import PlatformError
from assessment_platform.core.logging import setup_logging
from assessment_platform.observability.health import health_router, readiness_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description=(
            "API for curriculum, assessment design, paper generation, and quality workflow."
        ),
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.exception_handler(PlatformError)
    async def platform_error_handler(_, exc: PlatformError):
        from fastapi.responses import JSONResponse

        return JSONResponse(status_code=400, content={"detail": str(exc)})

    app.include_router(health_router)
    app.include_router(readiness_router)

    v1 = settings.api_v1_prefix
    for router in (
        auth.router,
        curriculum.router,
        board_profiles.router,
        questions.router,
        solutions.router,
        blueprints.router,
        papers.router,
        answer_keys.router,
        workflow.router,
        quality.router,
        analytics.router,
        ai.router,
        connectors.router,
        administration.router,
    ):
        app.include_router(router, prefix=v1)

    return app


app = create_app()