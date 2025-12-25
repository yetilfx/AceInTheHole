"""
Pytest Configuration and Fixtures

Shared test configuration and fixtures for the test suite.
"""

import pytest
from typing import AsyncGenerator
from unittest.mock import AsyncMock

from aceinthehole.models.config import ClientConfig


@pytest.fixture
def sample_config() -> ClientConfig:
    """Sample configuration for testing."""
    return ClientConfig(
        api_host="https://clob.polymarket.com",
        chain_id=137,
        private_key="0x" + "0" * 64,  # Dummy private key for testing
        request_timeout=30,
        max_retries=3,
        retry_delay=1.0,
        log_level="INFO",
    )


@pytest.fixture
def mock_client() -> AsyncMock:
    """Mock Polymarket client for testing."""
    client = AsyncMock()
    client.connect.return_value = True
    client.get_connection_status.return_value = {"connected": True, "authenticated": True}
    return client


@pytest.fixture
async def async_client() -> AsyncGenerator[AsyncMock, None]:
    """Async mock client fixture."""
    client = AsyncMock()
    yield client
    if hasattr(client, 'close'):
        await client.close()