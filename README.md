# Daily Finance Briefing

Daily Finance Briefing is a small Python MVP that collects major market prices, computes day-over-day changes, and renders a concise HTML + JSON report.

## Goals

- Collect domestic/global index, FX, and commodity data with FinanceDataReader.
- Compare latest close vs previous close and calculate change percent.
- Generate report outputs under date-based folders.
- Run automatically on weekdays at 10:00 KST using GitHub Actions.

## Project Structure

```text
config/
  markets.yaml
src/
  daily_finance_briefing/
    __init__.py
    __main__.py
    cli.py
    collector.py
    models.py
    renderer.py
    storage.py
templates/
  briefing.html.j2
tests/
.github/workflows/
  daily-finance-briefing.yml
```

## Quick Start

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e .
python -m daily_finance_briefing generate
```

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
python -m daily_finance_briefing generate
```

## Output

Each run writes files to:

```text
output/YYYY-MM-DD/briefing.html
output/YYYY-MM-DD/briefing.json
```

If data collection fails for a symbol, the symbol remains in the report with status `error` and values as `N/A`.

## Automation (GitHub Actions)

Workflow trigger:

- Weekdays 10:00 KST (`0 1 * * 1-5`, UTC)
- Manual trigger (`workflow_dispatch`)

Generated artifacts are uploaded from `output/`.

## Conflict Avoidance Note for PR

To reduce apply/merge conflicts across repos, this project uses direct file add/update changes and avoids rename-dependent patch flows.
