from __future__ import annotations

from collections import defaultdict
from datetime import datetime
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .models import MarketSnapshot


def render_html(
    snapshots: list[MarketSnapshot],
    generated_at: datetime,
    template_dir: Path,
) -> str:
    env = Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = env.get_template("briefing.html.j2")

    grouped: dict[str, list[MarketSnapshot]] = defaultdict(list)
    for item in snapshots:
        grouped[item.group].append(item)

    return template.render(
        generated_at=generated_at.strftime("%Y-%m-%d %H:%M:%S %Z"),
        groups=dict(grouped),
    )

