from __future__ import annotations

from core.models import CampaignStats
from core.rankings import top_by_ctr, top_by_lowest_cpa


def _stats(campaign_id: str, impressions: int, clicks: int, spend_cents: int, conversions: int) -> CampaignStats:
    return CampaignStats(
        campaign_id=campaign_id,
        total_impressions=impressions,
        total_clicks=clicks,
        total_spend_cents=spend_cents,
        total_conversions=conversions,
    )


def test_top_by_ctr_orders_descending_and_limits():
    stats = {
        "LOW": _stats("LOW", 10000, 100, 1000, 5),  # CTR 0.01
        "HIGH": _stats("HIGH", 10000, 500, 1000, 5),  # CTR 0.05
        "MID": _stats("MID", 10000, 300, 1000, 5),  # CTR 0.03
    }

    result = top_by_ctr(stats, limit=2)

    assert [s.campaign_id for s in result] == ["HIGH", "MID"]


def test_top_by_ctr_excludes_zero_impressions():
    stats = {
        "ZERO": _stats("ZERO", 0, 0, 0, 0),
        "OK": _stats("OK", 10000, 500, 1000, 5),
    }

    result = top_by_ctr(stats)

    assert [s.campaign_id for s in result] == ["OK"]


def test_top_by_lowest_cpa_excludes_zero_conversions():
    stats = {
        "NOCONV": _stats("NOCONV", 10000, 500, 1000, 0),
        "CHEAP": _stats("CHEAP", 10000, 500, 1000, 10),  # CPA 1.00
        "EXPENSIVE": _stats("EXPENSIVE", 10000, 500, 5000, 10),  # CPA 5.00
    }

    result = top_by_lowest_cpa(stats)

    assert [s.campaign_id for s in result] == ["CHEAP", "EXPENSIVE"]


def test_top_by_lowest_cpa_respects_limit():
    stats = {
        f"CMP{i}": _stats(f"CMP{i}", 1000, 50, 100 * i, 10) for i in range(1, 15)
    }

    result = top_by_lowest_cpa(stats, limit=10)

    assert len(result) == 10
    assert result[0].campaign_id == "CMP1"
