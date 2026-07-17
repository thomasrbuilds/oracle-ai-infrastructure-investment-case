"""Run and optionally validate the complete Oracle analysis pipeline."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.generate_charts import CHART_DIR, generate_all
from src.orcl_model import OUTPUT_PATH, ROOT, write_summary


EXPECTED_CHARTS = {
    "historical_revenue_mix.png",
    "cash_flow_and_capex.png",
    "capital_commitments.png",
    "scenario_valuation.png",
    "terminal_value_sensitivity.png",
    "technical_risk_map.png",
}


def validate_outputs() -> None:
    """Raise an exception if generated artifacts are missing or internally inconsistent."""
    if not OUTPUT_PATH.exists():
        raise FileNotFoundError(OUTPUT_PATH)
    with OUTPUT_PATH.open("r", encoding="utf-8") as handle:
        summary = json.load(handle)
    assert summary["valuation_at_115"]["share_price"] == 115.0
    assert summary["financing_dilution_at_115"]["atm_new_shares_millions"] > 170
    assert len(summary["scenarios_at_115"]) == 3
    for name in EXPECTED_CHARTS:
        path = CHART_DIR / name
        if not path.exists() or path.stat().st_size < 10_000:
            raise RuntimeError(f"Chart is missing or unexpectedly small: {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the deterministic model and generated chart files.",
    )
    args = parser.parse_args()
    write_summary()
    generate_all()
    if args.check:
        validate_outputs()
    print(f"Analysis complete: {ROOT}")


if __name__ == "__main__":
    main()
