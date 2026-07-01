from __future__ import annotations

from core.aggregator import aggregate
from core.reader import Row


def test_aggregate_sums_multiple_rows_same_campaign():
    rows = [
        Row(campaign_id="CMP001", impressions=12000, clicks=300, spend_cents=4550, conversions=12),
        Row(campaign_id="CMP001", impressions=14000, clicks=340, spend_cents=4820, conversions=15),
    ]

    stats = aggregate(rows)

    assert set(stats.keys()) == {"CMP001"}
    campaign = stats["CMP001"]
    assert campaign.total_impressions == 26000
    assert campaign.total_clicks == 640
    assert campaign.total_spend == 93.70
    assert campaign.total_conversions == 27


def test_aggregate_keeps_campaigns_separate():
    rows = [
        Row(campaign_id="CMP001", impressions=12000, clicks=300, spend_cents=4550, conversions=12),
        Row(campaign_id="CMP002", impressions=8000, clicks=120, spend_cents=2800, conversions=4),
    ]

    stats = aggregate(rows)

    assert set(stats.keys()) == {"CMP001", "CMP002"}


def test_ctr_is_none_when_zero_impressions():
    rows = [Row(campaign_id="CMP001", impressions=0, clicks=0, spend_cents=0, conversions=0)]

    stats = aggregate(rows)

    assert stats["CMP001"].ctr is None


def test_cpa_is_none_when_zero_conversions():
    rows = [Row(campaign_id="CMP001", impressions=1000, clicks=10, spend_cents=500, conversions=0)]

    stats = aggregate(rows)

    assert stats["CMP001"].cpa is None


def test_ctr_and_cpa_values():
    rows = [Row(campaign_id="CMP001", impressions=12000, clicks=300, spend_cents=4550, conversions=12)]

    stats = aggregate(rows)
    campaign = stats["CMP001"]

    assert round(campaign.ctr, 4) == 0.0250
    assert round(campaign.cpa, 2) == 3.79
