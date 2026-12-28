# CurrentIQ · CAISO CRR Trading

The simulation compares auction prices with expected congestion payouts and limits exposure at each location.

**Simulated results · January 1, 2023 – November 30, 2026 · 47 months**

Results include modeled auction execution and settlement charges.

[One-page brief](investor-brief.pdf) · [Records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)

## Results

| Record | P&L / year | Sharpe | ROC | Max drawdown | Worst month | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Monthly](data/strategies/core/monthly.csv)** | $1,162,255 | 3.15 | 61.17% | -4.93% | -$42,530 | 40 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. The largest month-end drawdown was -$93,628 on $1,900,000 of modeled funding.

![Cumulative simulated P&L and month-end drawdown](assets/performance.png)

## Trading P&L by year

| Record | 2023 | 2024 | 2025 | 2026 to Nov | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Simulation | $1,305,119 | $1,604,657 | $684,819 | $957,568 | $4,552,164 |

Each year shows the actual period covered. The 2026 column is a partial year.

[Monthly](data/strategies/core/monthly.csv) · [Annual](data/strategies/core/annual.csv) · [Capital](data/strategies/core/capital.csv) · [Daily](data/strategies/core/daily.csv) · [Weekly](data/strategies/core/weekly.csv)

[Contact CurrentIQ](mailto:info@currentiq.app) · [CurrentIQ](https://currentiq.app/)
