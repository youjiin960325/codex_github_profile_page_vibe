from daily_finance_briefing.collector import compute_change_pct


def test_compute_change_pct_up():
    assert round(compute_change_pct(100.0, 110.0), 2) == 10.00


def test_compute_change_pct_down():
    assert round(compute_change_pct(100.0, 90.0), 2) == -10.00


def test_compute_change_pct_zero_change():
    assert round(compute_change_pct(100.0, 100.0), 2) == 0.00


def test_compute_change_pct_zero_base():
    assert compute_change_pct(0.0, 100.0) == 0.0

