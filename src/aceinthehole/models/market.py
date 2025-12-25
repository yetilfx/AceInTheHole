"""
Market Data Models

Pydantic models for market-related data structures.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Dict, List


@dataclass
class Market:
    """Market information data structure."""
    id: str
    question: str
    description: str
    end_date: datetime
    volume: Decimal
    liquidity: Decimal
    yes_price: Decimal
    no_price: Decimal


@dataclass
class MarketPrices:
    """Market price information."""
    market_id: str
    yes_price: Decimal
    no_price: Decimal
    last_updated: datetime


@dataclass
class OrderBookEntry:
    """Order book entry."""
    price: Decimal
    size: Decimal


@dataclass
class OrderBook:
    """Market order book data structure."""
    market_id: str
    bids: List[OrderBookEntry]
    asks: List[OrderBookEntry]
    last_updated: datetime