"""
تنظیمات Aerich.

برای استفاده عملی:
  aerich init -t app.infrastructure.database.migration_config.TORTOISE_ORM
  aerich init-db
  aerich migrate
  aerich upgrade

در محیط واقعی، تغییر ساختار دیتابیس را با migration مدیریت کنید؛
generate_schemas فقط برای نمونه‌های توسعه‌ای و تست‌های کنترل‌شده مناسب است.
"""
from app.core.config import settings

TORTOISE_ORM = {
    "connections": {"default": settings.database_url},
    "apps": {
        "models": {
            "models": [
                "app.infrastructure.database.models.question",
                "aerich.models",
            ],
            "default_connection": "default",
        }
    },
}
