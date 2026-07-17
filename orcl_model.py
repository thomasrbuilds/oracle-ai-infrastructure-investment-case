"""Deterministic valuation helpers for the Oracle investment-case repository.

The model intentionally uses a transparent earnings/multiple framework. A conventional
DCF would imply false precision while Oracle is running deeply negative free cash flow
and the timing, utilization and lease economics of its AI capacity remain uncertain.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
FINANCIALS_PATH = ROOT / "oracle_financials.json"
SCENARIOS_PATH = ROOT / "scenarios.json"
OUTPUT_PATH = ROOT / "model_summary.json"


def load_json(path: Path) -> dict[str, Any]:
    """Load a UTF-8 JSON document."""
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def valuation_snapshot(financials: dict[str, Any], price: float) -> dict[str, float]:
    """Calculate equity and enterprise-value metrics at a supplied share price."""
    fy26 = financials["historical"]["FY2026"]
    balance = financials["balance_sheet"]["FY2026"]
    shares_m = balance["common_shares_outstanding_millions"]
    market_cap_m = price * shares_m
    enterprise_value_m = market_cap_m + balance["net_debt"]
    annual_dividend = financials["market_snapshot"]["annual_common_dividend_per_share"]
    fy27 = financials["management_guidance"]["FY2027"]

    return {
        "share_price": round(price, 2),
        "market_cap_b": round(market_cap_m / 1000, 2),
        "enterprise_value_before_uncommenced_leases_b": round(enterprise_value_m / 1000, 2),
        "gaap_pe_fy2026": round(price / fy26["diluted_eps_gaap"], 2),
        "underlying_non_gaap_pe_fy2026": round(
            price / fy26["diluted_eps_non_gaap_underlying"], 2
        ),
        "management_guidance_pe_fy2027": round(price / fy27["non_gaap_eps"], 2),
        "price_to_sales_fy2026": round(market_cap_m / fy26["total_revenue"], 2),
        "price_to_sales_fy2027_guidance": round(market_cap_m / fy27["total_revenue"], 2),
        "dividend_yield_percent": round(100 * annual_dividend / price, 2),
        "net_debt_b": round(balance["net_debt"] / 1000, 2),
    }


def financing_dilution(financials: dict[str, Any], issuance_price: float) -> dict[str, float]:
    """Estimate disclosed ATM and mandatory-convertible share dilution."""
    balance = financials["balance_sheet"]["FY2026"]
    commitments = financials["capital_commitments"]
    current_shares_m = balance["common_shares_outstanding_millions"]
    atm_shares_m = commitments["atm_common_equity_program"] / issuance_price
    preferred = commitments["preferred_stock"]
    minimum_pref_m = preferred["minimum_common_shares_on_conversion_millions"]
    maximum_pref_m = preferred["maximum_common_shares_on_conversion_millions"]

    return {
        "assumed_atm_issuance_price": round(issuance_price, 2),
        "atm_new_shares_millions": round(atm_shares_m, 2),
        "atm_new_shares_as_percent_of_current": round(100 * atm_shares_m / current_shares_m, 2),
        "atm_post_money_dilution_percent": round(
            100 * atm_shares_m / (current_shares_m + atm_shares_m), 2
        ),
        "preferred_minimum_new_shares_millions": round(minimum_pref_m, 2),
        "preferred_maximum_new_shares_millions": round(maximum_pref_m, 2),
        "combined_max_new_shares_millions": round(atm_shares_m + maximum_pref_m, 2),
        "combined_max_new_shares_as_percent_of_current": round(
            100 * (atm_shares_m + maximum_pref_m) / current_shares_m, 2
        ),
    }


def annualized_total_return(
    entry_price: float,
    terminal_price: float,
    annual_dividend: float,
    years: int,
) -> float:
    """Return annualized total return, assuming flat annual cash dividends."""
    terminal_value = terminal_price + annual_dividend * years
    return (terminal_value / entry_price) ** (1 / years) - 1


def scenario_results(scenarios: dict[str, Any], entry_price: float) -> list[dict[str, Any]]:
    """Calculate FY2030 terminal values and return profiles."""
    valuation = scenarios["valuation"]
    years = int(valuation["holding_period_years"])
    annual_dividend = float(valuation["annual_dividend_per_share"])
    results: list[dict[str, Any]] = []

    for name, case in valuation["scenarios"].items():
        terminal_eps = float(case["eps"]["FY2030"])
        terminal_pe = float(case["terminal_pe"])
        terminal_price = terminal_eps * terminal_pe
        total_dividends = annual_dividend * years
        cagr = annualized_total_return(
            entry_price, terminal_price, annual_dividend, years
        )
        results.append(
            {
                "scenario": name,
                "probability_weight": case["probability_weight"],
                "fy2030_revenue_b": case["revenue"]["FY2030"],
                "fy2030_eps": terminal_eps,
                "terminal_pe": terminal_pe,
                "terminal_price": round(terminal_price, 2),
                "assumed_dividends_received": round(total_dividends, 2),
                "annualized_total_return_percent": round(100 * cagr, 2),
                "description": case["description"],
            }
        )
    return results


def probability_weighted_value(results: list[dict[str, Any]]) -> float:
    """Calculate a probability-weighted terminal share price."""
    return round(
        sum(row["probability_weight"] * row["terminal_price"] for row in results),
        2,
    )


def entry_price_for_target_return(
    terminal_price: float,
    annual_dividend: float,
    years: int,
    target_return: float,
) -> float:
    """Solve the maximum entry price for a desired annualized total return."""
    terminal_value = terminal_price + annual_dividend * years
    return terminal_value / ((1 + target_return) ** years)


def sensitivity_grid(
    eps_values: list[float] | None = None,
    pe_values: list[float] | None = None,
) -> dict[str, Any]:
    """Build a terminal price sensitivity table."""
    eps_values = eps_values or [8, 10, 12, 14, 16, 18, 20, 22]
    pe_values = pe_values or [10, 12, 14, 16, 18]
    values = [[round(eps * pe, 2) for pe in pe_values] for eps in eps_values]
    return {"eps": eps_values, "pe": pe_values, "terminal_prices": values}


def build_summary(
    financials: dict[str, Any],
    scenarios: dict[str, Any],
) -> dict[str, Any]:
    """Create the complete deterministic output payload."""
    valuation = scenarios["valuation"]
    reference_price = float(valuation["reference_entry_price"])
    market_price = float(valuation["market_snapshot_price"])
    reference_results = scenario_results(scenarios, reference_price)
    market_results = scenario_results(scenarios, market_price)
    base = next(row for row in reference_results if row["scenario"] == "Base")
    years = int(valuation["holding_period_years"])
    annual_dividend = float(valuation["annual_dividend_per_share"])

    return {
        "metadata": {
            "data_cutoff": financials["metadata"]["data_cutoff"],
            "model": "FY2030 EPS x terminal P/E with flat dividends",
            "warning": "Illustrative analysis, not investment advice or a prediction.",
        },
        "valuation_at_115": valuation_snapshot(financials, reference_price),
        "valuation_at_market_snapshot": valuation_snapshot(financials, market_price),
        "financing_dilution_at_115": financing_dilution(financials, reference_price),
        "scenarios_at_115": reference_results,
        "scenarios_at_market_snapshot": market_results,
        "probability_weighted_terminal_price": probability_weighted_value(reference_results),
        "base_case_entry_price_for_15_percent_return": round(
            entry_price_for_target_return(
                base["terminal_price"], annual_dividend, years, 0.15
            ),
            2,
        ),
        "base_case_entry_price_for_20_percent_return": round(
            entry_price_for_target_return(
                base["terminal_price"], annual_dividend, years, 0.20
            ),
            2,
        ),
        "sensitivity": sensitivity_grid(),
        "illustrative_scale_plan": scenarios["illustrative_scale_plan"],
        "thesis_invalidation_checks": scenarios["thesis_invalidation_checks"],
    }


def write_summary(output_path: Path = OUTPUT_PATH) -> dict[str, Any]:
    """Load inputs, build the model and write formatted JSON output."""
    financials = load_json(FINANCIALS_PATH)
    scenarios = load_json(SCENARIOS_PATH)
    summary = build_summary(financials, scenarios)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as handle:
        json.dump(summary, handle, indent=2)
        handle.write("\n")
    return summary


if __name__ == "__main__":
    write_summary()
