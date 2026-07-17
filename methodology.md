# Methodology and Model Design

## Purpose

This project answers a decision question rather than trying to predict the next candle: does Oracle offer an attractive long-term risk/reward near a $115 entry after accounting for its AI growth, capital intensity, financing, dilution and technical breakdown?

The design principles are:

1. Separate reported facts from assumptions.
2. Prefer primary filings for historical financials.
3. Make every calculation deterministic and reviewable.
4. Avoid false precision where the evidence is weak.
5. Evaluate outcomes per share, not only at the company level.

## Data hierarchy

| Classification | Treatment |
|---|---|
| Oracle 10-K and earnings release | Reported historical facts and management guidance |
| OpenAI announcements | Primary evidence for Stargate, capacity and OpenAI funding |
| S&P rating action | Independent credit analysis and concentration estimate |
| Reuters / Wall Street Journal reporting | Clearly labeled secondary evidence for contract and capex details not quantified in filings |
| User-supplied weekly chart | Manually interpreted technical zones; no fabricated OHLC series |
| Scenario assumptions | Stored separately in `scenarios.json` |

The snapshot is frozen at **17 July 2026**. Re-running the model does not silently fetch new market data, which keeps historical conclusions reproducible.

## Units

- Historical financial-statement values in `oracle_financials.json` are USD millions unless stated otherwise.
- Scenario revenue values are USD billions.
- EPS, share prices and P/E multiples are in U.S. dollars or unitless multiples.
- Share counts are millions.

## Core valuation calculations

### Equity value

```text
market capitalization = share price × common shares outstanding
```

The model uses 2,880.471M common shares outstanding as of 12 June 2026.

### Enterprise value

```text
enterprise value = market capitalization + total borrowings − cash and marketable securities
```

This simplified enterprise value deliberately excludes the mandatory convertible preferred and uncommenced leases. The output labels that limitation explicitly. The $260B of uncommenced leases is not added mechanically because it is undiscounted and associated with future revenue-producing assets. It is analyzed separately as a fixed-commitment risk.

### Free cash flow

```text
free cash flow = operating cash flow − capital expenditures
```

FY2026 operating cash flow includes $4.592B of customer prepayments with a significant financing component. The project does not subtract the full amount from OCF because prepayments are contractual cash flows, but it highlights them so readers do not interpret the 54% OCF growth as entirely recurring operating conversion.

### Dilution

```text
ATM new shares = $20,000M ÷ assumed issuance price

new shares as % of current = new shares ÷ current shares

post-money dilution = new shares ÷ (current shares + new shares)
```

The preferred share range comes directly from the 10-K conversion terms: 50,000 preferred shares convert into 499.8126-624.7657 common shares each, or approximately 24.99M-31.24M common shares.

### Scenario terminal value

```text
FY2030 terminal price = FY2030 EPS × terminal P/E
```

### Annualized total return

```text
annualized return = ((terminal price + annual dividend × years) ÷ entry price)^(1 ÷ years) − 1
```

The model assumes a flat $2.00 annual common dividend for four years. It does not reinvest dividends or model taxes.

### Entry price for a required return

```text
maximum entry = (terminal price + total dividends) ÷ (1 + required return)^years
```

Under the base case—$225 terminal value and $8 of dividends—the maximum modeled entry is approximately $133 for a 15% annualized return and $112 for a 20% annualized return.

## Why the model does not use a DCF

Oracle's FY2026 free cash flow is -$23.7B, and FY2027 net capex is indicated around $70B. A DCF would require highly subjective assumptions for:

- the year capex normalizes;
- maintenance versus growth capex;
- long-run data-center utilization;
- OCI gross and operating margins;
- lease commencement and discount rates;
- compute price deflation;
- counterparty performance;
- share issuance and financing costs;
- terminal capital intensity.

Those variables dominate the output. Presenting a single DCF fair value would conceal rather than reduce uncertainty. An EPS/multiple matrix exposes the two variables most likely to drive the market's FY2030 valuation and lets reviewers substitute their own assumptions.

## Scenario construction

### Bear

- FY2030 revenue: $125B
- FY2030 EPS: $9
- terminal P/E: 11x
- rationale: slower capacity deployment, weak margins, high financing cost and a compressed multiple

### Base

- FY2030 revenue: $175B
- FY2030 EPS: $15
- terminal P/E: 15x
- rationale: FY2027 guidance is met and OCI scales, but results remain below management's ambition because of depreciation, interest and dilution

### Bull

- FY2030 revenue: $225B
- FY2030 EPS: $21
- terminal P/E: 17x
- rationale: Oracle substantially delivers the FY2030 ambition reported at its October 2025 analyst meeting

The 30%/50%/20% weights are explicitly subjective. They are included to make the expected-value discussion transparent, not to claim statistical calibration.

## Technical method

The technical map uses ranges manually interpreted from the user's weekly TradingView chart. The project does not contain exchange-sourced weekly OHLCV data and therefore does not calculate indicators or backtest the pattern.

The head-and-shoulders assessment uses:

- a left shoulder around $190-$200;
- a head at $345.72;
- a right shoulder around $210-$220;
- a neckline around $135-$145;
- a weekly break below the neckline with elevated volume.

No textbook measured-move target is used. The parabolic height of the head makes that projection unstable and economically implausible. Technical analysis is used only for risk staging and confirmation.

## Scaling method

The scale plan is state-dependent, not a stack of permanent limit orders. Each tranche should require a fresh check of guidance, financing, counterparty health and technical behavior. Reserving 20% for confirmation accepts a higher price in exchange for better evidence.

The allocations are illustrative and sum to 100% of a **predefined Oracle position**, not 100% of an investor's portfolio. Portfolio size, liquidity needs, taxes and risk tolerance are outside this model.

## Validation

`test_model.py` verifies:

- historical revenue components reconcile to total revenue;
- operating cash flow less capex reconciles to free cash flow;
- scenario EPS × P/E values reconcile;
- ATM dilution math is correct;
- required-return entry math is correct.

`python run_analysis.py --check` regenerates all outputs and verifies that required chart files exist and are non-trivial.

## Known limitations

- No live market-data feed.
- No customer-level RPO disclosure from Oracle.
- No project-level OCI margin or return-on-invested-capital data.
- No discounting of individual lease streams.
- No tax modeling, dividend reinvestment or transaction costs.
- No probability calibration from a statistical model.
- No direct measurement of technical-pattern reliability.
- Management guidance and outside reports can change after the cutoff date.

The model is therefore a disciplined framework for updating beliefs, not a substitute for current filings or suitability analysis.
