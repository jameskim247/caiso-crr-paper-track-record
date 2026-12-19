# CurrentIQ | CAISO CRR Trading

January 2023 through November 2026  /  Hypothetical results in USD

[Investor brief](data/docs/currentiq-caiso-crr-investor-brief.pdf) · [Overview](data/docs/caiso-crr-investor-overview.md)

> **Under revision (December 19, 2026).** A review of the auction assumptions behind these hypothetical results found that they are highly sensitive to how competing bids are modeled. Alternative reconstructions produce materially different results, including losses. The figures below should not be relied on as representative of expected performance. They will be replaced when the review is complete.

## Provisional estimates · October–November 2026

| Delivery | Status | Original estimate | Reconciled P&L | Revision |
|---|---|---:|---:|---:|
| October 2026 | **PROVISIONAL** | $131,766.63 | — | — |
| November 2026 | **PROVISIONAL** | −$166,476.93 | — | — |

These hypothetical estimates can change. The ledger, total P&L, Sharpe and drawdown include provisional months. Reconciled P&L is a simulation using published inputs. No live trades occurred.

The December 15 estimates used proxy deductions. Reconciliation applies the monthly market-wide deduction calculated from published CAISO payments. Individual accounts may differ. [Monthly reconciliation CSV](data/core/provisional.csv)

**Net $9,210,644    |    Sharpe 3.511    |    Daily drawdown $-262,255**

![Performance](data/docs/assets/performance.svg)

| Year | Through | Net USD | Daily MDD | Sharpe |
| --- | --- | --- | --- | --- |
| 2023 | 2023-12-31 | $2,982,358 | $-149,586 | 3.791 |
| 2024 | 2024-12-31 | $941,535 | $-262,255 | 2.093 |
| 2025 | 2025-12-31 | $3,322,105 | $-137,682 | 4.977 |
| 2026 | 2026-11-30 | $1,964,646 | $-175,151 | 3.713 |
| Total | 2026-11-30 | $9,210,644 | $-262,255 | 3.511 |

Month-end maximum drawdown was $-196,265. The table measures daily peak-to-trough losses within each period. Sharpe uses monthly net results, sample volatility and a zero reference rate, annualized by the square root of 12.

This hypothetical replay uses published auction prices and estimated awards. It assumes no price impact or financing expense. Executable volume at this size is unverified. Results include bid and holding fees and estimated market-wide settlement deductions. Fixed overhead is excluded.

Auction economics accrue over delivery hours. Daily results do not represent cash movements. The simulation withheld November 2024 bids because timely endpoint eligibility could not be established. All displayed periods enter the statistics.

Historical results through November 2026 use three times the base size. December is a reconstruction when included. No live trades.

[Daily ledger](data/core/daily.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Risk](data/risk/stress.csv) · [Checksums](proof/records.sha256)
