# CurrentIQ | CAISO CRR Trading

January 2023 through November 2026  /  Hypothetical results in USD

[Investor brief](data/docs/currentiq-caiso-crr-investor-brief.pdf) · [Overview](data/docs/caiso-crr-investor-overview.md)

> **Restated December 20, 2026.** The retrospective simulation fills competitive bid segments at published prices. Actual awards are unknown. Results are sensitive to competing bids and network constraints.

## Provisional estimates · October–November 2026

| Delivery | Status | Original estimate | Reconciled P&L | Revision |
|---|---|---:|---:|---:|
| October 2026 | **PROVISIONAL** | $131,881.96 | — | — |
| November 2026 | **PROVISIONAL** | −$166,647.66 | — | — |

These hypothetical estimates can change. The ledger, total P&L, Sharpe and drawdown include provisional months. Reconciled P&L is a simulation using published inputs. No live trades occurred.

The restated estimates used proxy deductions. Reconciliation applies the monthly market-wide deduction calculated from published CAISO payments. Individual accounts may differ. [Monthly reconciliation CSV](data/core/provisional.csv)

**Net $9,222,927    |    Sharpe 3.515    |    Daily drawdown $-262,376**

![Performance](data/docs/assets/performance.svg)

| Year | Through | Net USD | Daily MDD | Sharpe |
| --- | --- | --- | --- | --- |
| 2023 | 2023-12-31 | $2,988,973 | $-149,762 | 3.796 |
| 2024 | 2024-12-31 | $944,793 | $-262,376 | 2.100 |
| 2025 | 2025-12-31 | $3,324,035 | $-137,780 | 4.981 |
| 2026 | 2026-11-30 | $1,965,127 | $-175,336 | 3.713 |
| Total | 2026-11-30 | $9,222,927 | $-262,376 | 3.515 |

Month-end maximum drawdown was $-196,356. The table measures daily peak-to-trough losses within each period. Sharpe uses monthly net results, sample volatility and a zero reference rate, annualized by the square root of 12.

This hypothetical replay uses published auction prices and estimated awards. It assumes no price impact or financing expense. Executable volume at this size is unverified. Results include bid and holding fees and estimated market-wide settlement deductions. Fixed overhead is excluded.

Auction economics accrue over delivery hours. Daily results do not represent cash movements. The simulation withheld November 2024 bids because timely endpoint eligibility could not be established. All displayed periods enter the statistics.

History through November 2026 uses three times base MW. December is a reconstruction when included. January 2027 has a separate pre-existing decision. Later public-data candidates differ from the historical model. No live trades.

[Daily ledger](data/core/daily.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Risk](data/risk/stress.csv) · [Checksums](proof/records.sha256)
