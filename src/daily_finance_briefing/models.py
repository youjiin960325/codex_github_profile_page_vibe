from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class MarketTarget:
    group: str
    label: str
    symbol: str


@dataclass(slots=True)
class MarketSnapshot:
    group: str
    label: str
    symbol: str
    latest_close: Optional[float]
    previous_close: Optional[float]
    change_pct: Optional[float]
    latest_date: Optional[str]
    previous_date: Optional[str]
    status: str
    error: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "group": self.group,
            "label": self.label,
            "symbol": self.symbol,
            "latest_close": self.latest_close,
            "previous_close": self.previous_close,
            "change_pct": self.change_pct,
            "latest_date": self.latest_date,
            "previous_date": self.previous_date,
            "status": self.status,
            "error": self.error,
        }

