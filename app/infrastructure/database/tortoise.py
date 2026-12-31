from tortoise import Tortoise

from app.core.config import settings


async def init_database() -> None:
    """ثبت مدل‌ها و ساخت اتصال‌های دیتابیس هنگام راه‌اندازی برنامه."""
    await Tortoise.init(
        db_url=settings.database_url,
        modules={"models": ["app.infrastructure.database.models.question"]},
    )


async def close_database() -> None:
    """بستن اتصال‌ها هنگام خاموش‌شدن برنامه."""
    await Tortoise.close_connections()
