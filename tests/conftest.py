from typing import AsyncGenerator
import httpx
import pytest_asyncio
from config.settings import settings


@pytest_asyncio.fixture
async def api_client() -> AsyncGenerator[httpx.AsyncClient, None]:
    async with httpx.AsyncClient(
        base_url=settings.api_base_url,
        timeout=settings.request_timeout,
    ) as client:
        yield client
