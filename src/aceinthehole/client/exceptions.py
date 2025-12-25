"""
Exception Classes

Custom exceptions for the Polymarket trading system.
"""

from typing import Optional


class PolymarketError(Exception):
    """Base exception class for all Polymarket-related errors."""
    
    def __init__(self, message: str, details: Optional[dict] = None):
        super().__init__(message)
        self.message = message
        self.details = details or {}


class ConnectionError(PolymarketError):
    """Raised when there are connection-related issues."""
    pass


class AuthenticationError(PolymarketError):
    """Raised when authentication fails."""
    pass


class APIError(PolymarketError):
    """Raised when API calls fail."""
    
    def __init__(self, message: str, status_code: Optional[int] = None, details: Optional[dict] = None):
        super().__init__(message, details)
        self.status_code = status_code


class RateLimitError(APIError):
    """Raised when API rate limits are exceeded."""
    
    def __init__(self, message: str = "Rate limit exceeded", retry_after: Optional[int] = None):
        super().__init__(message)
        self.retry_after = retry_after


class ValidationError(PolymarketError):
    """Raised when data validation fails."""
    pass


class ConfigurationError(PolymarketError):
    """Raised when configuration is invalid."""
    pass