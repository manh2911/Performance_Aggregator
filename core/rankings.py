from __future__ import annotations

from core.models import CampaignStats


def top_by_ctr(stats: dict[str, CampaignStats], limit: int = 10) -> list[CampaignStats]:
    """Top campaigns by highest CTR. Excludes campaigns with no CTR (0 impressions)."""
    ranked = [s for s in stats.values() if s.ctr is not None]
    ranked.sort(key=lambda s: s.ctr, reverse=True)
    return ranked[:limit]


def top_by_lowest_cpa(stats: dict[str, CampaignStats], limit: int = 10) -> list[CampaignStats]:
    """Top campaigns by lowest CPA. Excludes campaigns with 0 conversions (no CPA)."""
    ranked = [s for s in stats.values() if s.cpa is not None]
    ranked.sort(key=lambda s: s.cpa)
    return ranked[:limit]
