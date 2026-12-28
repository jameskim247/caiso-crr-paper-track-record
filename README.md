# CurrentIQ · CAISO CRR Trading

The strategy trades differences between the auction price and expected congestion, subject to exposure limits.

**Simulated results · January 1, 2023 – November 30, 2026 · 47 months**  
After modeled auction execution and settlement charges. We selected this strategy after reviewing the historical period.

[One-page brief](investor-brief.pdf) · [Records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)

**Record change · December 27, 2026.** This simulation replaces the [previous report](https://github.com/jameskim247/caiso-crr-paper-track-record/tree/caba799a534574e9797381cc437544636e33c6b5). Its results stand alone. Earlier figures and paper decisions are excluded.

The [superseded January 2027 receipt](proof/receipts/195c5bd971b7120a9d135bebc2839015e695b24828091855566e472d3e297840.tsr) timestamps the previous paper decision on December 18, 2026 at 18:02:02 UTC. It verifies the timing of a digest. It does not establish an award, profit or loss for this version.

## Results

| Strategy | P&L / year | Sharpe | ROC | Max drawdown | Worst month | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Core](data/strategies/core/monthly.csv)** | $1,162,255 | 3.15 | 61.17% | -4.93% | -$42,530 | 40 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. The largest month-end drawdown was -$93,628 on $1,900,000 of modeled funding. Intramonth losses can be larger.

![Cumulative simulated P&L and month-end drawdown](assets/performance.png)

## Trading P&L by year

| Strategy | 2023 | 2024 | 2025 | 2026 to Nov | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Core | $1,305,119 | $1,604,657 | $684,819 | $957,568 | $4,552,164 |

Each year shows the actual period covered. The 2026 column is a partial year.

[Monthly](data/strategies/core/monthly.csv) · [Annual](data/strategies/core/annual.csv) · [Capital](data/strategies/core/capital.csv) · [Daily](data/strategies/core/daily.csv) · [Weekly](data/strategies/core/weekly.csv)

## Risks and coverage

The model estimates partial awards and changes in clearing prices. Historical replays cannot establish the incremental volume available at those prices.

Historical simulations cannot establish executable volume or future returns. Only independently verified observations from this same strategy may extend the record. No prospective results are included.

[Contact CurrentIQ](mailto:info@currentiq.app) · [CurrentIQ](https://currentiq.app/)
