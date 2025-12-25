"""
Position Data Models

Pydantic models for position-related data structures.
"""

from dataclasses import dataclass
from decimal import Decimal
from typing import List


@dataclass
class Position:
    """Position information data structure."""
    market_id: str
    market_name: str
    token_id: str
    size: Decimal
    average_price: Decimal
    current_price: Decimal
    unrealized_pnl: Decimal


@dataclass
class PnLInfo:
    """Profit and Loss information."""
    realized_pnl: Decimal
    unrealized_pnl: Decimal
    total_pnl: Decimal


@dataclass
class PortfolioSummary:
    """Portfolio summary information."""
    total_value: Decimal
    total_pnl: Decimal
    positions: List[Position]