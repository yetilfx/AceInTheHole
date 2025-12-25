"""
API Client Layer

Handles direct interaction with Polymarket CLOB API, including authentication and network communication.
"""

from .polymarket_client import PolymarketClient
from .exceptions import (
    PolymarketError,
    ConnectionError,
    AuthenticationError,
    APIError,
    RateLimitError,
    ValidationError,
)

__all__ = [
    "PolymarketClient",
    "PolymarketError",
    "ConnectionError", 
    "AuthenticationError",
    "APIError",
    "RateLimitError",
    "ValidationError",
]