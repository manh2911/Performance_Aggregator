from __future__ import annotations

from collections.abc import Iterable

from core.models import CampaignStats
from core.reader import Row


def aggregate(rows: Iterable[Row]) -> dict[str, CampaignStats]:
    """Aggregate rows by campaign_id. Memory usage scales with the number of unique
    campaigns, not with row count/file size, since rows are processed as a stream."""
    stats: dict[str, CampaignStats] = {}
    for row in rows:
        entry = stats.get(row.campaign_id)
        if entry is None:
            entry = CampaignStats(campaign_id=row.campaign_id)
            stats[row.campaign_id] = entry
        entry.add_row(row.impressions, row.clicks, row.spend_cents, row.conversions)
    return stats
