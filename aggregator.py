#!/usr/bin/env python3
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from core.aggregator import aggregate
from core.reader import stream_rows
from core.rankings import top_by_ctr, top_by_lowest_cpa
from core.writer import write_ranking_csv

logger = logging.getLogger(__name__)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Aggregate ad performance data by campaign_id from a large CSV file."
    )
    parser.add_argument("--input", required=True, help="Path to the input CSV file")
    parser.add_argument("--output", required=True, help="Directory to write the result files to")
    parser.add_argument(
        "--top", type=int, default=10, help="Number of campaigns to keep in each list (default 10)"
    )
    return parser.parse_args(argv)


def run(input_path: Path, output_dir: Path, top_n: int = 10) -> None:
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    stats = aggregate(stream_rows(input_path))
    if not stats:
        logger.warning("No valid data rows found in %s", input_path)

    write_ranking_csv(output_dir / "top10_ctr.csv", top_by_ctr(stats, top_n))
    write_ranking_csv(output_dir / "top10_cpa.csv", top_by_lowest_cpa(stats, top_n))


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
    args = parse_args(argv)

    try:
        run(Path(args.input), Path(args.output), args.top)
    except (FileNotFoundError, ValueError) as exc:
        logger.error(str(exc))
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
