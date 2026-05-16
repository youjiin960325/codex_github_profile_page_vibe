from datetime import date, datetime
from pathlib import Path

from daily_finance_briefing.models import MarketSnapshot
from daily_finance_briefing.storage import output_dir, save_outputs


def test_output_dir():
    base = Path("output")
    got = output_dir(base, date(2026, 5, 16))
    assert str(got).endswith("output/2026-05-16") or str(got).endswith("output\\2026-05-16")


def test_save_outputs(tmp_path):
    snap = MarketSnapshot(
        group="Global",
        label="NASDAQ Composite",
        symbol="IXIC",
        latest_close=18000.0,
        previous_close=17900.0,
        change_pct=0.5586,
        latest_date="2026-05-16",
        previous_date="2026-05-15",
        status="ok",
    )
    html_path, json_path = save_outputs(
        base_output_dir=tmp_path,
        run_date=date(2026, 5, 16),
        generated_at=datetime(2026, 5, 16, 10, 0, 0),
        snapshots=[snap],
        html_content="<html>ok</html>",
    )
    assert html_path.exists()
    assert json_path.exists()

