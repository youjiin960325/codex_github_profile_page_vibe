from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from .collector import collect_snapshots, load_targets
from .renderer import render_html
from .storage import save_outputs


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Daily Finance Briefing generator")
    parser.add_argument("command", choices=["generate"], help="Command to run")
    parser.add_argument("--config", default="config/markets.yaml", help="Path to markets config")
    parser.add_argument("--output", default="output", help="Base output directory")
    parser.add_argument("--template-dir", default="templates", help="Template directory")
    parser.add_argument("--lookback-days", type=int, default=14, help="Lookback window in days")
    return parser.parse_args()


def run_generate(args: argparse.Namespace) -> int:
    seoul = ZoneInfo("Asia/Seoul")
    generated_at = datetime.now(tz=seoul)
    run_date = generated_at.date()

    targets = load_targets(args.config)
    snapshots = collect_snapshots(targets=targets, lookback_days=args.lookback_days, today=run_date)
    html = render_html(
        snapshots=snapshots,
        generated_at=generated_at,
        template_dir=Path(args.template_dir),
    )
    html_path, json_path = save_outputs(
        base_output_dir=Path(args.output),
        run_date=run_date,
        generated_at=generated_at,
        snapshots=snapshots,
        html_content=html,
    )
    print(f"Generated: {html_path}")
    print(f"Generated: {json_path}")
    return 0


def main() -> int:
    args = parse_args()
    if args.command == "generate":
        return run_generate(args)
    raise ValueError(f"Unsupported command: {args.command}")

