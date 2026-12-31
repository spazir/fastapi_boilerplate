import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.fixture
async def client():
    """
    این fixture فقط نمونه پایه HTTP است.
    تست E2E واقعی باید دیتابیس تست جداگانه و lifespan مناسب را راه‌اندازی کند.
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac
