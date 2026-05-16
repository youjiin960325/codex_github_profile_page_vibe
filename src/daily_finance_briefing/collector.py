from __future__ import annotations

from datetime import date, timedelta
from typing import Iterable, List

import FinanceDataReader as fdr
import yaml

from .models import MarketSnapshot, MarketTarget


def load_targets(config_path: str) -> List[MarketTarget]:
    with open(config_path, "r", encoding="utf-8") as f:
        raw = yaml.safe_load(f) or {}
    targets: list[MarketTarget] = []
    for group in raw.get("groups", []):
        group_name = str(group.get("name", "Unknown"))
        for item in group.get("items", []):
            targets.append(
                MarketTarget(
                    group=group_name,
                    label=str(item["label"]),
                    symbol=str(item["symbol"]),
                )
            )
    return targets


def compute_change_pct(previous_close: float, latest_close: float) -> float:
    if previous_close == 0:
        return 0.0
    return ((latest_close - previous_close) / previous_close) * 100.0


def _safe_float(value) -> float | None:
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def collect_snapshots(
    targets: Iterable[MarketTarget],
    lookback_days: int = 14,
    today: date | None = None,
) -> list[MarketSnapshot]:
    base_day = today or date.today()
    start_day = base_day - timedelta(days=lookback_days)
    snapshots: list[MarketSnapshot] = []

    for target in targets:
        try:
            frame = fdr.DataReader(target.symbol, start_day.isoformat(), base_day.isoformat())
            if frame is None or frame.empty:
                snapshots.append(
                    MarketSnapshot(
                        group=target.group,
                        label=target.label,
                        symbol=target.symbol,
                        latest_close=None,
                        previous_close=None,
                        change_pct=None,
                        latest_date=None,
                        previous_date=None,
                        status="error",
                        error="no_data",
                    )
                )
                continue

            closes = frame["Close"].dropna()
            if len(closes) < 2:
                snapshots.append(
                    MarketSnapshot(
                        group=target.group,
                        label=target.label,
                        symbol=target.symbol,
                        latest_close=None,
                        previous_close=None,
                        change_pct=None,
                        latest_date=None,
                        previous_date=None,
                        status="error",
                        error="insufficient_data",
                    )
                )
                continue

            latest_idx = closes.index[-1]
            previous_idx = closes.index[-2]
            latest_close = _safe_float(closes.iloc[-1])
            previous_close = _safe_float(closes.iloc[-2])

            if latest_close is None or previous_close is None:
                snapshots.append(
                    MarketSnapshot(
                        group=target.group,
                        label=target.label,
                        symbol=target.symbol,
                        latest_close=None,
                        previous_close=None,
                        change_pct=None,
                        latest_date=None,
                        previous_date=None,
                        status="error",
                        error="invalid_numeric_data",
                    )
                )
                continue

            snapshots.append(
                MarketSnapshot(
                    group=target.group,
                    label=target.label,
                    symbol=target.symbol,
                    latest_close=latest_close,
                    previous_close=previous_close,
                    change_pct=compute_change_pct(previous_close, latest_close),
                    latest_date=latest_idx.strftime("%Y-%m-%d"),
                    previous_date=previous_idx.strftime("%Y-%m-%d"),
                    status="ok",
                )
            )
        except Exception as exc:  # noqa: BLE001
            snapshots.append(
                MarketSnapshot(
                    group=target.group,
                    label=target.label,
                    symbol=target.symbol,
                    latest_close=None,
                    previous_close=None,
                    change_pct=None,
                    latest_date=None,
                    previous_date=None,
                    status="error",
                    error=str(exc),
                )
            )
    return snapshots

