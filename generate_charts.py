"""Generate deterministic publication-ready charts from the repository data."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

os.environ.setdefault("MPLCONFIGDIR", "/tmp/orcl-matplotlib")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

from orcl_model import FINANCIALS_PATH, OUTPUT_PATH, ROOT, SCENARIOS_PATH, load_json


CHART_DIR = ROOT
ORACLE_RED = "#F80000"
INK = "#111827"
SLATE = "#64748B"
LIGHT = "#E2E8F0"
GREEN = "#0F9D73"
AMBER = "#D97706"
BLUE = "#2563EB"


def _style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": LIGHT,
            "axes.labelcolor": INK,
            "axes.titlecolor": INK,
            "xtick.color": SLATE,
            "ytick.color": SLATE,
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.titleweight": "bold",
            "axes.titlesize": 15,
            "axes.grid": True,
            "grid.color": LIGHT,
            "grid.linewidth": 0.7,
            "grid.alpha": 0.7,
            "axes.axisbelow": True,
        }
    )


def _save(fig: plt.Figure, name: str) -> None:
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(CHART_DIR / name, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _billions(value: float, _position: int) -> str:
    return f"${value:.0f}B"


def historical_revenue_chart(financials: dict[str, Any]) -> None:
    years = ["FY2024", "FY2025", "FY2026"]
    categories = [
        ("OCI", "cloud_infrastructure_revenue", ORACLE_RED),
        ("Cloud applications", "cloud_applications_revenue", "#EF6A6A"),
        ("Software", "software_revenue", INK),
        ("Hardware", "hardware_revenue", "#94A3B8"),
        ("Services", "services_revenue", "#CBD5E1"),
    ]
    x = np.arange(len(years))
    bottom = np.zeros(len(years))
    fig, ax = plt.subplots(figsize=(9.6, 5.6))
    for label, key, color in categories:
        values = np.array([financials["historical"][year][key] / 1000 for year in years])
        ax.bar(x, values, bottom=bottom, label=label, color=color, width=0.62)
        bottom += values
    for idx, total in enumerate(bottom):
        ax.text(idx, total + 1.1, f"${total:.1f}B", ha="center", weight="bold", color=INK)
    ax.set_title("Oracle's growth is increasingly an OCI story", loc="left", pad=30)
    ax.text(
        0,
        1.01,
        "Reported revenue mix; fiscal years ended May 31",
        transform=ax.transAxes,
        color=SLATE,
    )
    ax.set_xticks(x, years)
    ax.set_ylim(0, 74)
    ax.set_ylabel("Revenue (USD billions)")
    ax.yaxis.set_major_formatter(FuncFormatter(_billions))
    ax.legend(frameon=False, ncol=3, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, "historical_revenue_mix.png")


def cash_flow_chart(financials: dict[str, Any]) -> None:
    years = ["FY2024", "FY2025", "FY2026"]
    x = np.arange(len(years))
    width = 0.24
    ocf = [financials["historical"][y]["operating_cash_flow"] / 1000 for y in years]
    capex = [-financials["historical"][y]["capital_expenditures"] / 1000 for y in years]
    fcf = [financials["historical"][y]["free_cash_flow"] / 1000 for y in years]
    fig, ax = plt.subplots(figsize=(9.6, 5.6))
    ax.bar(x - width, ocf, width, label="Operating cash flow", color=GREEN)
    ax.bar(x, capex, width, label="Capital expenditures", color=ORACLE_RED)
    ax.bar(x + width, fcf, width, label="Free cash flow", color=INK)
    ax.axhline(0, color=SLATE, linewidth=0.9)
    ax.set_title(
        "The AI buildout has overwhelmed internally generated cash", loc="left", pad=30
    )
    ax.text(
        0,
        1.01,
        "FY2026 OCF includes $4.6B of customer prepayments with a financing component",
        transform=ax.transAxes,
        color=SLATE,
    )
    ax.set_xticks(x, years)
    ax.set_ylabel("Cash flow (USD billions)")
    ax.yaxis.set_major_formatter(FuncFormatter(_billions))
    ax.legend(frameon=False, ncol=3, loc="lower left")
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, "cash_flow_and_capex.png")


def commitments_chart(financials: dict[str, Any]) -> None:
    balance = financials["balance_sheet"]["FY2026"]
    capital = financials["capital_commitments"]
    labels = [
        "Borrowings",
        "Recognized\nlease liabilities",
        "Uncommenced\ndata-center leases",
        "Purchase\nobligations*",
    ]
    values = [
        balance["total_borrowings"] / 1000,
        (capital["operating_lease_liability"] + capital["finance_lease_liability"]) / 1000,
        capital["additional_uncommenced_data_center_leases"] / 1000,
        (
            capital["unconditional_purchase_obligations"]
            + capital["subsequent_cloud_infrastructure_purchase_commitments"]
        )
        / 1000,
    ]
    colors = [INK, SLATE, ORACLE_RED, AMBER]
    fig, ax = plt.subplots(figsize=(9.6, 5.6))
    bars = ax.bar(labels, values, color=colors, width=0.64)
    for bar, value in zip(bars, values, strict=True):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 5,
            f"${value:.1f}B",
            ha="center",
            weight="bold",
            color=INK,
        )
    ax.set_title(
        "The disclosed capital stack extends far beyond headline debt", loc="left", pad=30
    )
    ax.text(
        0,
        1.01,
        "Categories are not additive valuation debt; uncommenced leases begin mainly in FY2027-FY2029",
        transform=ax.transAxes,
        color=SLATE,
    )
    ax.set_ylim(0, 295)
    ax.set_ylabel("Disclosed amount (USD billions)")
    ax.yaxis.set_major_formatter(FuncFormatter(_billions))
    ax.text(
        0.99,
        -0.18,
        "*Includes USD 13.3B at FY2026 year-end plus USD 19B entered into subsequently.",
        transform=ax.transAxes,
        ha="right",
        color=SLATE,
        fontsize=9,
    )
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, "capital_commitments.png")


def scenario_chart(summary: dict[str, Any]) -> None:
    results = summary["scenarios_at_115"]
    names = [row["scenario"] for row in results]
    prices = [row["terminal_price"] for row in results]
    returns = [row["annualized_total_return_percent"] for row in results]
    colors = [ORACLE_RED, BLUE, GREEN]
    fig, ax = plt.subplots(figsize=(9.6, 5.6))
    bars = ax.bar(names, prices, color=colors, width=0.58)
    ax.axhline(115, color=INK, linewidth=1.2, linestyle="--", label="$115 reference entry")
    for bar, price, annual_return in zip(bars, prices, returns, strict=True):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            price - 10,
            f"${price:.0f}\n{annual_return:.1f}% annualized*",
            ha="center",
            va="top",
            weight="bold",
            color="white",
        )
    ax.set_title(
        "At $115, the payoff is attractive only if execution holds", loc="left", pad=30
    )
    ax.text(
        0,
        1.01,
        "FY2030 terminal value = scenario EPS x terminal P/E",
        transform=ax.transAxes,
        color=SLATE,
    )
    ax.set_ylim(0, 410)
    ax.set_ylabel("Illustrative FY2030 share value")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"${value:.0f}"))
    ax.legend(frameon=False, loc="upper left")
    ax.text(
        0.99,
        -0.14,
        "*Includes $2.00 annual dividends; assumes four years. Scenarios are not predictions.",
        transform=ax.transAxes,
        ha="right",
        color=SLATE,
        fontsize=9,
    )
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, "scenario_valuation.png")


def sensitivity_chart(summary: dict[str, Any]) -> None:
    grid = summary["sensitivity"]
    eps_values = grid["eps"]
    pe_values = grid["pe"]
    matrix = np.array(grid["terminal_prices"])
    fig, ax = plt.subplots(figsize=(9.6, 6.1))
    image = ax.imshow(matrix, cmap="RdYlGn", aspect="auto", vmin=80, vmax=396)
    ax.set_xticks(np.arange(len(pe_values)), [f"{value:.0f}x" for value in pe_values])
    ax.set_yticks(np.arange(len(eps_values)), [f"${value:.0f}" for value in eps_values])
    ax.set_xlabel("FY2030 terminal P/E")
    ax.set_ylabel("FY2030 EPS")
    ax.set_title(
        "Terminal value sensitivity: earnings matter as much as the story",
        loc="left",
        pad=18,
    )
    for i in range(len(eps_values)):
        for j in range(len(pe_values)):
            value = matrix[i, j]
            text_color = "white" if value < 115 or value > 330 else INK
            ax.text(j, i, f"${value:.0f}", ha="center", va="center", color=text_color)
    cbar = fig.colorbar(image, ax=ax, pad=0.02)
    cbar.set_label("FY2030 share value")
    ax.grid(False)
    _save(fig, "terminal_value_sensitivity.png")


def technical_risk_map(financials: dict[str, Any], scenarios: dict[str, Any]) -> None:
    current = financials["market_snapshot"]["share_price"]
    fig, ax = plt.subplots(figsize=(10.5, 4.9))
    ax.set_xlim(85, 155)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.grid(axis="x")

    zones = [
        (92, 97, "Capitulation reserve\n$92-$97", "#FECACA"),
        (102, 107, "Major support\n$102-$107", "#FED7AA"),
        (112, 116, "First support\n$112-$116", "#FEF3C7"),
        (120, 125, "Probe zone\n$120-$125", "#DBEAFE"),
        (135, 145, "Broken neckline / reclaim\n$135-$145", "#D1FAE5"),
    ]
    heights = [0.36, 0.56, 0.36, 0.56, 0.38]
    for (low, high, label, color), height in zip(zones, heights, strict=True):
        ax.axvspan(low, high, ymin=0.15, ymax=0.78, color=color, alpha=0.95)
        ax.text((low + high) / 2, height, label, ha="center", va="center", fontsize=9, color=INK)
    ax.axvline(current, color=ORACLE_RED, linewidth=2.2)
    ax.text(current, 0.91, f"Snapshot ${current:.2f}", ha="center", color=ORACLE_RED, weight="bold")
    ax.set_title(
        "Weekly breakdown argues for staged entries, not a single perfect bid",
        loc="left",
        pad=30,
    )
    ax.text(
        0,
        1.01,
        "Manual zones from the supplied chart; no projected price path and no textbook H&S target",
        transform=ax.transAxes,
        color=SLATE,
    )
    ax.set_xlabel("ORCL share price (USD)")
    ax.spines[["top", "right", "left"]].set_visible(False)
    _save(fig, "technical_risk_map.png")


def generate_all() -> None:
    _style()
    financials = load_json(FINANCIALS_PATH)
    scenarios = load_json(SCENARIOS_PATH)
    with OUTPUT_PATH.open("r", encoding="utf-8") as handle:
        summary = json.load(handle)
    historical_revenue_chart(financials)
    cash_flow_chart(financials)
    commitments_chart(financials)
    scenario_chart(summary)
    sensitivity_chart(summary)
    technical_risk_map(financials, scenarios)


if __name__ == "__main__":
    generate_all()
