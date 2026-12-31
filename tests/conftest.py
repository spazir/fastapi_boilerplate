import pytest
from httpx import ASGITransport, AsyncClient

from app.main import create_app


@pytest.fixture
async def client():
    """
    این fixture فقط نمونه پایه HTTP است.
    تست E2E واقعی باید دیتابیس تست جداگانه و lifespan مناسب را راه‌اندازی کند.
    """
    transport = ASGITransport(app=create_app())
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
