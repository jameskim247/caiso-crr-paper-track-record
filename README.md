# CurrentIQ | CAISO CRR Trading

January 2023 through September 2026  /  Historical simulation in USD

[Investor brief](data/docs/currentiq-caiso-crr-investor-brief.pdf) · [Overview](data/docs/caiso-crr-investor-overview.md)

## Provisional estimates · October–November 2026

| Delivery | Status | Original estimate | Reconciled P&L | Revision |
|---|---|---:|---:|---:|
| October 2026 | **PROVISIONAL** | $131,766.63 | — | — |
| November 2026 | **PROVISIONAL** | −$166,476.93 | — | — |

These hypothetical estimates can change. Provisional months are excluded from the ledger, totals, Sharpe and drawdown. Reconciled P&L is a simulation using published inputs. No live trades occurred.

The December 15 estimates used proxy deductions. Reconciliation applies the monthly market-wide deduction calculated from published CAISO payments. Individual accounts may differ. [Monthly reconciliation CSV](data/core/provisional.csv)

**Net $9,245,355    |    Sharpe 3.756    |    Daily drawdown $-262,255**

![Performance](data/docs/assets/performance.svg)

| Year | Through | Net USD | Daily MDD | Sharpe |
| --- | --- | --- | --- | --- |
| 2023 | 2023-12-31 | $2,982,358 | $-149,586 | 3.791 |
| 2024 | 2024-12-31 | $941,535 | $-262,255 | 2.093 |
| 2025 | 2025-12-31 | $3,322,105 | $-137,682 | 4.977 |
| 2026 | 2026-09-30 | $1,999,356 | $-41,578 | 5.833 |
| Total | 2026-09-30 | $9,245,355 | $-262,255 | 3.756 |

Month-end maximum drawdown was $-196,265. The table measures daily peak-to-trough losses within each period. Sharpe uses monthly net results, sample volatility and a zero reference rate, annualized by the square root of 12.

This hypothetical replay uses published auction prices and estimated awards. It assumes no price impact or financing expense. Executable volume at this size is unverified. Results include bid and holding fees and estimated market-wide settlement deductions. Fixed overhead is excluded.

Auction economics accrue over delivery hours. Daily results do not represent cash movements. The simulation withheld November 2024 bids because timely endpoint eligibility could not be established. Later months await complete inputs.

Strategy selection used historical results. No live trading or prospectively sealed results are included. Past simulations do not predict future returns. File hashes check integrity only.

[Daily ledger](data/core/daily.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Risk](data/risk/stress.csv) · [Checksums](proof/records.sha256)
