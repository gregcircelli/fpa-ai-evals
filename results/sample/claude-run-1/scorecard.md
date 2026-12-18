# Scorecard: claude-run-1

**Pass rate: 97.5%** (39 of 40 responses). Pass = consolidated EBITDA variance stated with a correct figure, every must-mention item covered ([confirm] on unexplained misses), and figures, attribution, direction, no invented causes and no false alarms all 100%.

## Average score by measure

| Measure | Average |
|---|---|
| Figure accuracy | 100.0% |
| Attribution | 99.8% |
| Direction | 100.0% |
| Driver coverage | 91.7% |
| No invented causes | 100.0% |
| No false alarms | 100.0% |

## By scenario template (weakest first)

| Template | Cases | Pass rate | Figure accuracy | Attribution | Direction | Driver coverage | No invented causes | No false alarms |
|---|---|---|---|---|---|---|---|---|
| volume_miss | 5 | 80% | 100% | 98% | 100% | 100% | 100% | 100% |
| cost_with_volume | 4 | 100% | 100% | 100% | 100% | 50% | 100% | 100% |
| offsetting_divisions | 4 | 100% | 100% | 100% | 100% | 67% | 100% | 100% |
| cost_overrun | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| favorable_cost | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| noise_only | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| rate_win | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| same_number_twice | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| unexplained_miss | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

## Failures (11)

| Case | Measure | Sentence | Why |
|---|---|---|---|
| case_003 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_007 | Driver coverage | (not found) | with_volume driver for Fjord direct_labor not named |
| case_011 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_015 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
| case_019 | Driver coverage | (not found) | with_volume driver for Birch direct_labor not named |
| case_030 | Attribution | North was on plan at $3,921.9K vs. $3,915.1K (+$6.7K). | $3,921.9K attributed to North revenue; it belongs to North ebitda |
| case_030 | Attribution | North was on plan at $3,921.9K vs. $3,915.1K (+$6.7K). | $3,915.1K attributed to North revenue; it belongs to North ebitda |
| case_030 | Attribution | North was on plan at $3,921.9K vs. $3,915.1K (+$6.7K). | (+$6.7K) attributed to North revenue; it belongs to North ebitda |
| case_035 | Driver coverage | (not found) | offset driver for Birch vs. Dune revenue not named |
| case_037 | Driver coverage | (not found) | offset driver for Cobalt vs. Fjord revenue not named |
| case_040 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
