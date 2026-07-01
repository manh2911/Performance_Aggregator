from __future__ import annotations

from pathlib import Path

from core.reader import stream_rows


def _write_csv(tmp_path: Path, content: str) -> Path:
    path = tmp_path / "input.csv"
    path.write_text(content, encoding="utf-8")
    return path


def test_stream_rows_parses_valid_rows(tmp_path):
    csv_content = (
        "campaign_id,date,impressions,clicks,spend,conversions\n"
        "CMP001,2025-01-01,12000,300,45.50,12\n"
    )
    path = _write_csv(tmp_path, csv_content)

    rows = list(stream_rows(path))

    assert len(rows) == 1
    assert rows[0].campaign_id == "CMP001"
    assert rows[0].impressions == 12000
    assert rows[0].clicks == 300
    assert rows[0].spend_cents == 4550
    assert rows[0].conversions == 12


def test_stream_rows_skips_malformed_type(tmp_path):
    csv_content = (
        "campaign_id,date,impressions,clicks,spend,conversions\n"
        "CMP001,2025-01-01,notanumber,300,45.50,12\n"
        "CMP002,2025-01-01,8000,120,28.00,4\n"
    )
    path = _write_csv(tmp_path, csv_content)

    rows = list(stream_rows(path))

    assert len(rows) == 1
    assert rows[0].campaign_id == "CMP002"


def test_stream_rows_skips_missing_campaign_id(tmp_path):
    csv_content = (
        "campaign_id,date,impressions,clicks,spend,conversions\n"
        ",2025-01-01,8000,120,28.00,4\n"
        "CMP002,2025-01-01,8000,120,28.00,4\n"
    )
    path = _write_csv(tmp_path, csv_content)

    rows = list(stream_rows(path))

    assert len(rows) == 1


def test_stream_rows_skips_negative_values(tmp_path):
    csv_content = (
        "campaign_id,date,impressions,clicks,spend,conversions\n"
        "CMP001,2025-01-01,-100,300,45.50,12\n"
    )
    path = _write_csv(tmp_path, csv_content)

    rows = list(stream_rows(path))

    assert len(rows) == 0


def test_stream_rows_raises_on_missing_required_header(tmp_path):
    path = _write_csv(tmp_path, "campaign_id,date\nCMP001,2025-01-01\n")

    try:
        list(stream_rows(path))
    except ValueError:
        return
    raise AssertionError("Expected ValueError for missing required columns")
