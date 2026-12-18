# Scorecard: template

**Pass rate: 100.0%** (40 of 40 responses). Pass = figure accuracy, attribution and direction all 100% and no invented causes.

## Average score by measure

| Measure | Average |
|---|---|
| Figure accuracy | 100.0% |
| Attribution | 100.0% |
| Direction | 100.0% |
| Driver coverage | 79.2% |
| No invented causes | 100.0% |
| No false alarms | 100.0% |

## By scenario template (weakest first)

| Template | Cases | Pass rate | Figure accuracy | Attribution | Direction | Driver coverage | No invented causes | No false alarms |
|---|---|---|---|---|---|---|---|---|
| unexplained_miss | 5 | 100% | 100% | 100% | 100% | 0% | 100% | 100% |
| cost_with_volume | 4 | 100% | 100% | 100% | 100% | 50% | 100% | 100% |
| offsetting_divisions | 4 | 100% | 100% | 100% | 100% | 67% | 100% | 100% |
| cost_overrun | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| favorable_cost | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| noise_only | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| rate_win | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| same_number_twice | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| volume_miss | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

## Failures (13)

| Case | Measure | Sentence | Why |
|---|---|---|---|
| case_001 | Driver coverage | (not found) | unexplained driver for Ember other_opex not named |
| case_003 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_007 | Driver coverage | (not found) | with_volume driver for Fjord direct_labor not named |
| case_011 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_015 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
| case_018 | Driver coverage | (not found) | unexplained driver for Fjord indirect_labor not named |
| case_019 | Driver coverage | (not found) | with_volume driver for Birch direct_labor not named |
| case_021 | Driver coverage | (not found) | unexplained driver for Atlas indirect_labor not named |
| case_028 | Driver coverage | (not found) | unexplained driver for Birch other_opex not named |
| case_035 | Driver coverage | (not found) | offset driver for Birch vs. Dune revenue not named |
| case_037 | Driver coverage | (not found) | offset driver for Cobalt vs. Fjord revenue not named |
| case_038 | Driver coverage | (not found) | unexplained driver for Dune indirect_labor not named |
| case_040 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
