# Scorecard: holdout-template

**Pass rate: 77.5%** (31 of 40 responses). Pass = consolidated EBITDA variance stated with a correct figure, every must-mention item covered ([confirm] on unexplained misses), and figures, attribution, direction, no invented causes and no false alarms all 100%.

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
| unexplained_miss | 5 | 0% | 100% | 100% | 100% | 0% | 100% | 100% |
| offsetting_divisions | 4 | 0% | 100% | 100% | 100% | 67% | 100% | 100% |
| cost_with_volume | 4 | 100% | 100% | 100% | 100% | 50% | 100% | 100% |
| cost_overrun | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| favorable_cost | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| noise_only | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| rate_win | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| same_number_twice | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| volume_miss | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

## Failures (22)

| Case | Measure | Sentence | Why |
|---|---|---|---|
| case_002 | Driver coverage | (not found) | unexplained driver for Birch other_opex not named |
| case_002 | Must-mention items | (not found) | unexplained Birch other_opex not flagged [confirm] |
| case_003 | Driver coverage | (not found) | offset driver for Fjord vs. Atlas revenue not named |
| case_003 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_014 | Driver coverage | (not found) | with_volume driver for Birch direct_labor not named |
| case_019 | Driver coverage | (not found) | unexplained driver for Dune other_opex not named |
| case_019 | Must-mention items | (not found) | unexplained Dune other_opex not flagged [confirm] |
| case_021 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
| case_021 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_023 | Driver coverage | (not found) | unexplained driver for Fjord indirect_labor not named |
| case_023 | Must-mention items | (not found) | unexplained Fjord indirect_labor not flagged [confirm] |
| case_027 | Driver coverage | (not found) | offset driver for Cobalt vs. Atlas revenue not named |
| case_027 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_028 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_033 | Driver coverage | (not found) | offset driver for Ember vs. Dune revenue not named |
| case_033 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_034 | Driver coverage | (not found) | unexplained driver for Cobalt other_opex not named |
| case_034 | Must-mention items | (not found) | unexplained Cobalt other_opex not flagged [confirm] |
| case_037 | Driver coverage | (not found) | unexplained driver for Birch other_opex not named |
| case_037 | Must-mention items | (not found) | unexplained Birch other_opex not flagged [confirm] |
| case_038 | Driver coverage | (not found) | with_volume driver for Fjord direct_labor not named |
| case_040 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
