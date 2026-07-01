from __future__ import annotations

import csv
import logging
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger(__name__)

REQUIRED_COLUMNS = ("campaign_id", "date", "impressions", "clicks", "spend", "conversions")


@dataclass
class Row:
    campaign_id: str
    impressions: int
    clicks: int
    spend_cents: int
    conversions: int


def _parse_row(raw: dict[str, str], line_number: int) -> Row | None:
    missing = [col for col in REQUIRED_COLUMNS if not raw.get(col)]
    if missing:
        logger.warning("Line %d: skipped, missing columns %s", line_number, missing)
        return None

    campaign_id = raw["campaign_id"].strip()
    if not campaign_id:
        logger.warning("Line %d: skipped, empty campaign_id", line_number)
        return None

    try:
        impressions = int(raw["impressions"])
        clicks = int(raw["clicks"])
        spend_cents = round(float(raw["spend"]) * 100)
        conversions = int(raw["conversions"])
    except ValueError as exc:
        logger.warning("Line %d: skipped, invalid data type (%s)", line_number, exc)
        return None

    if impressions < 0 or clicks < 0 or spend_cents < 0 or conversions < 0:
        logger.warning("Line %d: skipped, negative value", line_number)
        return None

    return Row(campaign_id, impressions, clicks, spend_cents, conversions)


def stream_rows(path: Path) -> Iterator[Row]:
    """Read the CSV file row by row (without loading the whole file into RAM) and validate it."""
    with path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError(f"CSV file is empty or has no header: {path}")

        missing_header = [col for col in REQUIRED_COLUMNS if col not in reader.fieldnames]
        if missing_header:
            raise ValueError(f"CSV file is missing required columns: {missing_header}")

        for line_number, raw in enumerate(reader, start=2):  # line 1 is the header
            row = _parse_row(raw, line_number)
            if row is not None:
                yield row
