from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.infrastructure.database.tortoise import close_database, init_database
from app.presentation.api.admin.questions import router as admin_questions_router
from app.presentation.api.exception_handlers import register_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    await init_database()
    try:
        yield
    finally:
        await close_database()


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    app.include_router(admin_questions_router, prefix="/api/v1")
    register_exception_handlers(app)

    @app.get("/health", tags=["سلامت"])
    async def health_check() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
