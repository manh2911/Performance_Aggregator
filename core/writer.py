from __future__ import annotations

import csv
from pathlib import Path

from core.models import CampaignStats

FIELDNAMES = (
    "campaign_id",
    "total_impressions",
    "total_clicks",
    "total_spend",
    "total_conversions",
    "CTR",
    "CPA",
)


def _format_row(stats: CampaignStats) -> dict[str, str | int]:
    return {
        "campaign_id": stats.campaign_id,
        "total_impressions": stats.total_impressions,
        "total_clicks": stats.total_clicks,
        "total_spend": f"{stats.total_spend:.2f}",
        "total_conversions": stats.total_conversions,
        "CTR": f"{stats.ctr:.4f}" if stats.ctr is not None else "",
        "CPA": f"{stats.cpa:.2f}" if stats.cpa is not None else "",
    }


def write_ranking_csv(path: Path, ranked_stats: list[CampaignStats]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        for stats in ranked_stats:
            writer.writerow(_format_row(stats))
