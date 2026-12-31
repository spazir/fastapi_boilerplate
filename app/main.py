from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.infrastructure.database.tortoise import close_database, init_database
from app.presentation.api.admin.questions import router as admin_questions_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # اتصال دیتابیس در چرخه عمر اپلیکیشن ساخته و در پایان بسته می‌شود.
    await init_database()
    yield
    await close_database()


app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.include_router(admin_questions_router, prefix="/api/v1")
register_exception_handlers(app)


@app.get("/health", tags=["سلامت"])
async def health_check():
    return {"status": "ok"}
