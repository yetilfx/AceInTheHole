"""
Order Data Models

Pydantic models for order-related data structures.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from enum import Enum


class OrderStatus(Enum):
    """Order status enumeration."""
    PENDING = "pending"
    OPEN = "open"
    FILLED = "filled"
    CANCELLED = "cancelled"
    REJECTED = "rejected"


@dataclass
class Order:
    """Order information data structure."""
    id: str
    market_id: str
    side: str  # "BUY" or "SELL"
    price: Decimal
    size: Decimal
    status: OrderStatus
    created_at: datetime
    filled_size: Decimal = Decimal('0')