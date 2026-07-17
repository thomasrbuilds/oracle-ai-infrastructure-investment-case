# Oracle's AI Infrastructure Pivot

### A reproducible investment case on growth, leverage, dilution and technical risk

[!\[Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python\&logoColor=white)](https://www.python.org/)
[!\[Research snapshot](https://img.shields.io/badge/data%20cutoff-2026--07--17-F80000)](./SOURCES.md)
[!\[CI](https://img.shields.io/badge/CI-GitHub\_Actions-2088FF?logo=githubactions\&logoColor=white)](.github/workflows/validate.yml)

> \*\*Decision in one line:\*\* At \*\*$115\*\*, Oracle offers attractive upside if its AI capacity converts into high-utilization, profitable revenue—but it is a leveraged execution case, not a simple “AI demand goes up” trade. A staged entry is more defensible than an all-in purchase while the weekly structure is broken.

This repository turns that claim into an auditable model. Reported facts, management guidance, outside reports and my scenario assumptions are deliberately kept separate.

**Snapshot:** 17 July 2026 · **Reference entry:** $115 · **Market snapshot:** $124.21 at the 16 July close · **Horizon:** FY2030  
**Status:** Research project, not investment advice.

## The thesis at a glance

Oracle is changing from a cash-generative enterprise software company into a hybrid software and capital-intensive AI infrastructure platform. The opportunity is large: OCI revenue grew **77%** in FY2026, total cloud revenue reached **$34.0B**, and remaining performance obligations (RPO) reached **$638B**. The cost of capturing that demand is also large: FY2026 capex was **$55.7B**, free cash flow fell to **-$23.7B**, borrowings reached **$129.5B**, and Oracle disclosed **$260B** of additional data-center lease commitments not yet on the balance sheet.

That produces a clean investment question:

> Will the return on Oracle's AI infrastructure exceed its rising cost of debt, leases, equity dilution and depreciation—on a \*\*per-share\*\* basis?

|FY2026 / current fact|Result|Why it matters|
|-|-:|-|
|Revenue|$67.4B, +17%|Growth accelerated materially|
|OCI revenue|$18.1B, +77%|Main growth engine|
|Cloud applications|$15.9B, +11%|Recurring software ballast|
|Software revenue|$24.5B, -1%|Mature base is not driving growth|
|RPO|$638B, +363%|Very large contracted backlog, but concentrated|
|Operating cash flow|$32.0B|Includes $4.6B of financing-component prepayments|
|Capital expenditures|$55.7B|Up from $6.9B in FY2024|
|Free cash flow|-$23.7B|External funding is necessary|
|Net debt|$97.6B|Before uncommenced leases|
|Additional lease commitments|$260B|Mainly begin FY2027-FY2029; 15-19 year terms|
|FY2027 guidance|$90B revenue; $8.05 non-GAAP EPS|Implies strong growth, but not free-cash-flow relief|

!\[Oracle historical revenue mix](charts/historical\_revenue\_mix.png)

## Why the stock is falling despite strong growth

The market is not disputing that AI needs data centers. It is repricing who bears the financing and execution risk.

1. **Capex overshot and remains extreme.** FY2026 capex reached $55.7B versus $21.2B in FY2025. Management indicated roughly $70B of FY2027 net capex, with a reported gross figure of $90B-$95B before $20B-$25B of customer reimbursements.
2. **Free cash flow is deeply negative.** FY2026 FCF was -$23.7B. The timing mismatch is straightforward: Oracle funds capacity before recognizing the contracted revenue.
3. **Debt and long leases reduce flexibility.** Borrowings rose by almost $37B in one year. The $260B of uncommenced leases is not current debt, but it is a long-dated fixed commitment tied largely to data centers.
4. **Dilution is visible.** Oracle has a $20B at-the-market (ATM) common equity program and a $5B mandatory convertible preferred outstanding.
5. **Customer concentration is unusually high.** S\&P estimated OpenAI represents roughly half of RPO when it downgraded Oracle to **BBB-**, one notch above speculative grade.
6. **The weekly chart broke down.** The supplied chart shows a plausible head-and-shoulders structure and a break below a roughly $135-$145 neckline on heavy volume.

!\[Oracle cash flow and capex](charts/cash\_flow\_and\_capex.png)

## Valuation at $115

The reference price is not a prediction that Oracle will trade at exactly $115. It is the user's proposed long-term entry level and a useful common denominator.

|Metric at $115|Model result|
|-|-:|
|Equity value|$331.3B|
|Enterprise value before uncommenced leases|$428.9B|
|FY2026 GAAP P/E|19.7x|
|FY2026 underlying non-GAAP P/E|16.8x|
|FY2027 guided non-GAAP P/E|14.3x|
|FY2027 guided price/sales|3.7x|
|Dividend yield|1.74%|

Oracle is not optically expensive at $115 relative to FY2027 guidance. It is also not obviously cheap after adjusting for the funding burden. The model therefore uses an EPS/multiple scenario framework instead of a conventional discounted-cash-flow model. A DCF would imply precision about capex normalization and long-run utilization that the disclosed evidence does not support.

### FY2030 scenarios

|Scenario|FY2030 revenue|FY2030 EPS|Terminal P/E|FY2030 value|Annualized total return from $115\*|
|-|-:|-:|-:|-:|-:|
|Bear|$125B|$9|11x|$99|-1.8%|
|Base|$175B|$15|15x|$225|19.3%|
|Bull|$225B|$21|17x|$357|33.5%|

\*Includes $2.00 of annual dividends for four years. Scenarios are assumptions, not price targets or forecasts.

!\[Oracle scenario valuation](charts/scenario\_valuation.png)

The subjective probability weights in the data file—30% bear, 50% base and 20% bull—produce a **$213.60** probability-weighted FY2030 terminal value before dividends. This is a decision aid, not statistical truth. The base case implies a maximum entry near **$133** for a 15% annualized return and near **$112** for a 20% annualized return.

!\[Oracle terminal value sensitivity](charts/terminal\_value\_sensitivity.png)

## Financing and dilution

The most important modeling adjustment is to focus on per-share outcomes.

* Oracle raised **$43B of senior notes** and **$5B of mandatory convertible preferred equity** in FY2026.
* It expects about **$40B** of debt and equity funding in FY2027, including the disclosed **$20B ATM** common equity program.
* If the entire ATM were issued at $115, it would create approximately **173.9M shares**, equal to **6.0%** of current common shares, or **5.7%** post-money dilution.
* The preferred converts into roughly **25.0M-31.2M common shares** in January 2029, subject to its terms.
* At $115, the ATM plus maximum preferred conversion would equal about **205.2M shares**, or **7.1%** of the current share count. This excludes ordinary stock compensation and any future financing.

The $260B lease figure should not be added mechanically to enterprise value: it represents undiscounted future commitments that have not commenced. It also should not be ignored. It reduces strategic flexibility and makes utilization, counterparty solvency and project-level margins critical.

!\[Oracle disclosed capital commitments](charts/capital\_commitments.png)

## Oracle and OpenAI: what the relationship actually is

**Oracle is not publicly disclosed as owning a direct equity stake in OpenAI in the sources reviewed for this project.** The relationship has three different layers:

* Oracle is an **initial equity funder of Stargate**, a separate AI infrastructure company/project alongside OpenAI, SoftBank and MGX.
* Oracle is a **technology and infrastructure partner**. OpenAI says the parties agreed to develop **4.5GW** of additional U.S. Stargate capacity, taking announced capacity under development above 5GW and more than two million chips.
* A **reported $300B, roughly five-year cloud contract** beginning in 2027 links Oracle's backlog to OpenAI's ability to fund and consume compute.

OpenAI's March 2026 funding announcement—$122B of committed capital at an $852B post-money valuation—improves its financing runway, but it does not remove Oracle's counterparty or infrastructure-return risk. A highly valued customer can still renegotiate, delay deployment, underutilize capacity or require additional funding.

## Technical risk and a no-hindsight entry framework

The weekly setup is legitimately concerning. The chart supplied for this project can be interpreted as:

* left shoulder around $190-$200;
* head at the $345.72 record high;
* right shoulder around $210-$220;
* neckline around $135-$145;
* a high-volume break below that neckline.

That is enough to call the pattern **confirmed or close to confirmed on a weekly-closing basis**, depending on the final candle. It is not a reason to invent a precise downside target. The parabolic head makes the textbook measured move economically implausible and technically fragile.

!\[Oracle technical risk map](charts/technical\_risk\_map.png)

An illustrative staged plan is encoded in [`data/scenarios.json`](data/scenarios.json):

|Stage|Allocation|Zone|State-dependent condition|
|-|-:|-:|-|
|Probe|10%|$120-$125|Optional only; trend remains damaged|
|First support|20%|$112-$116|Recheck financing and guidance first|
|Major support|30%|$102-$107|Add only if the fundamental thesis remains intact|
|Capitulation reserve|20%|$92-$97|For market-wide stress, not thesis failure|
|Confirmation reserve|20%|$135-$145|Deploy after a weekly base/reclaim, even at a higher price|

This is designed to reduce dependence on hindsight. It deliberately reserves capital for both lower prices **and** confirmation. The efficient rule is not “buy every dip”; it is “buy only while the state of the thesis still matches the reason for the tranche.”

## What would invalidate the thesis?

The thesis should be reviewed—not defended—if any of these occur:

* FY2027 revenue guidance is cut materially without a matching reduction in capex.
* OCI growth slows sharply before the new capacity reaches stable utilization.
* OpenAI or another large counterparty restructures, delays or fails to fund commitments.
* Oracle loses investment-grade status or funding costs impair project returns.
* Equity issuance materially exceeds the disclosed ATM without better per-share economics.
* Management cannot show a credible route back to positive free cash flow after the buildout.

## Reproduce the analysis

```bash
git clone https://github.com/thomasrbuilds/oracle-ai-infrastructure-investment-case.git
cd oracle-ai-infrastructure-investment-case
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python run\_analysis.py --check
python -m unittest discover -s tests -v
```

Or use the Makefile:

```bash
make all
make test
```

The pipeline rewrites [`outputs/model\_summary.json`](outputs/model_summary.json) and all chart PNGs from the frozen JSON inputs. The GitHub Actions workflow runs the same validation on every push and pull request.

## Repository map

```text
.
├── README.md                         # Research summary and decision framework
├── SOURCES.md                        # Primary/secondary source register
├── data/
│   ├── oracle\_financials.json        # Reported snapshot and source URLs
│   └── scenarios.json                # Explicit assumptions and scale plan
├── src/
│   ├── orcl\_model.py                 # Valuation and dilution calculations
│   └── generate\_charts.py            # Reproducible visualizations
├── notebooks/orcl\_valuation.ipynb    # Walk-through for reviewers
├── reports/oracle\_investment\_memo.md # Full investment memo
├── docs/                             # Methodology, data dictionary, publishing notes
├── tests/test\_model.py               # Reconciliation and model tests
├── outputs/model\_summary.json        # Deterministic calculated output
├── charts/                           # Generated research figures
└── .github/workflows/validate.yml    # CI validation
```

## Bottom line

At $115, I would classify Oracle as a **moderately attractive, high-variance long-term setup**, not a high-confidence “can’t miss” buy. The AI infrastructure demand thesis is credible; the shareholder-return thesis still needs proof. The weekly breakdown supports scaling rather than front-loading, while the fundamental case requires monitoring utilization, OCI margins, funding costs, dilution and OpenAI concentration—not merely revenue growth.

For the complete argument, read the [investment memo](reports/oracle_investment_memo.md), [methodology](docs/methodology.md) and [source register](SOURCES.md).

\---

This repository is for education and portfolio demonstration only. It is not personalized investment, legal, accounting or tax advice. Historical results, management guidance and scenarios can change materially. Verify current filings and market data before making any decision.

