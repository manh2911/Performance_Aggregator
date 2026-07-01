from __future__ import annotations

import csv

from aggregator import main


def _write_csv(tmp_path, content: str):
    path = tmp_path / "input.csv"
    path.write_text(content, encoding="utf-8")
    return path


def test_main_end_to_end_produces_both_csv_files(tmp_path):
    csv_content = (
        "campaign_id,date,impressions,clicks,spend,conversions\n"
        "CMP001,2025-01-01,12000,300,45.50,12\n"
        "CMP002,2025-01-01,8000,120,28.00,0\n"
    )
    input_path = _write_csv(tmp_path, csv_content)
    output_dir = tmp_path / "results"

    exit_code = main(["--input", str(input_path), "--output", str(output_dir)])

    assert exit_code == 0
    assert (output_dir / "top10_ctr.csv").exists()
    assert (output_dir / "top10_cpa.csv").exists()

    with (output_dir / "top10_cpa.csv").open(newline="", encoding="utf-8") as handle:
        cpa_rows = list(csv.DictReader(handle))
    assert all(row["campaign_id"] != "CMP002" for row in cpa_rows)


def test_main_returns_error_code_for_missing_input(tmp_path):
    exit_code = main(["--input", str(tmp_path / "missing.csv"), "--output", str(tmp_path / "out")])

    assert exit_code == 1
