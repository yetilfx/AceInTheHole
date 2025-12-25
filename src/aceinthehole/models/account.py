"""
Account Data Models

Pydantic models for account-related data structures.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Optional


@dataclass
class AccountInfo:
    """Account information data structure."""
    address: str
    status: str
    created_at: datetime
    last_active: datetime


@dataclass
class Balance:
    """Balance information for a specific token."""
    token: str
    amount: Decimal
    usd_value: Optional[Decimal] = None