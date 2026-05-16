from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path

from .models import MarketSnapshot


def output_dir(base_output_dir: Path, run_date: date) -> Path:
    return base_output_dir / run_date.strftime("%Y-%m-%d")


def save_outputs(
    base_output_dir: Path,
    run_date: date,
    generated_at: datetime,
    snapshots: list[MarketSnapshot],
    html_content: str,
) -> tuple[Path, Path]:
    folder = output_dir(base_output_dir, run_date)
    folder.mkdir(parents=True, exist_ok=True)

    html_path = folder / "briefing.html"
    json_path = folder / "briefing.json"

    html_path.write_text(html_content, encoding="utf-8")

    payload = {
        "generated_at": generated_at.isoformat(),
        "run_date": run_date.isoformat(),
        "items": [snapshot.to_dict() for snapshot in snapshots],
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return html_path, json_path

