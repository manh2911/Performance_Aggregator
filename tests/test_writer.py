from __future__ import annotations

import csv
from pathlib import Path

from core.models import CampaignStats
from core.writer import write_ranking_csv


def test_write_ranking_csv_format(tmp_path):
    stats = [
        CampaignStats(
            campaign_id="CMP001",
            total_impressions=125000,
            total_clicks=6250,
            total_spend_cents=1250050,
            total_conversions=625,
        )
    ]
    output_path = tmp_path / "results" / "top10_ctr.csv"

    write_ranking_csv(output_path, stats)

    with output_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 1
    row = rows[0]
    assert row["campaign_id"] == "CMP001"
    assert row["total_impressions"] == "125000"
    assert row["total_clicks"] == "6250"
    assert row["total_spend"] == "12500.50"
    assert row["total_conversions"] == "625"
    assert row["CTR"] == "0.0500"
    assert row["CPA"] == "20.00"


def test_write_ranking_csv_blank_cpa_when_none(tmp_path):
    stats = [
        CampaignStats(
            campaign_id="CMP004",
            total_impressions=1000,
            total_clicks=10,
            total_spend_cents=500,
            total_conversions=0,
        )
    ]
    output_path = tmp_path / "top10_ctr.csv"

    write_ranking_csv(output_path, stats)

    with output_path.open(newline="", encoding="utf-8") as handle:
        row = next(csv.DictReader(handle))

    assert row["CPA"] == ""


def test_write_ranking_csv_creates_output_directory(tmp_path):
    output_path = tmp_path / "nested" / "dir" / "top10_cpa.csv"

    write_ranking_csv(output_path, [])

    assert output_path.exists()
