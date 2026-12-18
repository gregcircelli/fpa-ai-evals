# Scorecard: claude-run-1

**Pass rate: 42.5%** (17 of 40 responses). Pass = consolidated EBITDA variance stated with a correct figure, every must-mention item covered ([confirm] on unexplained misses), and figures, attribution, direction, no invented causes and no false alarms all 100%.

## Average score by measure

| Measure | Average |
|---|---|
| Figure accuracy | 98.7% |
| Attribution | 98.3% |
| Direction | 100.0% |
| Driver coverage | 81.7% |
| No invented causes | 100.0% |
| No false alarms | 100.0% |

## By scenario template (weakest first)

| Template | Cases | Pass rate | Figure accuracy | Attribution | Direction | Driver coverage | No invented causes | No false alarms |
|---|---|---|---|---|---|---|---|---|
| noise_only | 4 | 0% | 91% | 100% | 100% | 0% | 100% | 100% |
| cost_overrun | 5 | 0% | 100% | 98% | 100% | 100% | 100% | 100% |
| unexplained_miss | 5 | 20% | 98% | 98% | 100% | 100% | 100% | 100% |
| favorable_cost | 4 | 25% | 99% | 98% | 100% | 100% | 100% | 100% |
| cost_with_volume | 4 | 50% | 100% | 98% | 100% | 50% | 100% | 100% |
| same_number_twice | 4 | 50% | 100% | 98% | 100% | 100% | 100% | 100% |
| volume_miss | 5 | 60% | 100% | 98% | 100% | 100% | 100% | 100% |
| offsetting_divisions | 4 | 75% | 100% | 98% | 100% | 67% | 100% | 100% |
| rate_win | 5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

## Failures (53)

| Case | Measure | Sentence | Why |
|---|---|---|---|
| case_001 | Attribution | The only material line is other opex, $2,339.5K vs. $2,215.6K (+$123.8K, +5.6% unfavorable), and almost all of it sits in Ember (South): $550.9K vs. $425.9K (+$124.9K, +29.3%), 8.9% of revenue vs. 6.9% budget (+2.0 pts). | $2,339.5K attributed to Ember other_opex; it belongs to Consolidated other_opex |
| case_001 | Attribution | The only material line is other opex, $2,339.5K vs. $2,215.6K (+$123.8K, +5.6% unfavorable), and almost all of it sits in Ember (South): $550.9K vs. $425.9K (+$124.9K, +29.3%), 8.9% of revenue vs. 6.9% budget (+2.0 pts). | $2,215.6K attributed to Ember other_opex; it belongs to Consolidated other_opex |
| case_001 | Attribution | The only material line is other opex, $2,339.5K vs. $2,215.6K (+$123.8K, +5.6% unfavorable), and almost all of it sits in Ember (South): $550.9K vs. $425.9K (+$124.9K, +29.3%), 8.9% of revenue vs. 6.9% budget (+2.0 pts). | (+$123.8K attributed to Ember other_opex; it belongs to Consolidated other_opex |
| case_001 | Attribution | The only material line is other opex, $2,339.5K vs. $2,215.6K (+$123.8K, +5.6% unfavorable), and almost all of it sits in Ember (South): $550.9K vs. $425.9K (+$124.9K, +29.3%), 8.9% of revenue vs. 6.9% budget (+2.0 pts). | +5.6% attributed to Ember other_opex; it belongs to Consolidated other_opex |
| case_003 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_004 | Attribution | Dune billable hours were 7,455 vs. 7,470 (-0.2%), so the overrun isn't volume-driven. | (-0.2%) attributed to Dune direct_labor; it belongs to Atlas subcontractors, Birch other_opex, Birch revenue, Cobalt revenue, Dune other_opex, Dune revenue, Dune subcontractors, Ember direct_labor, Ember ebitda, Ember gross_margin, Fjord indirect_labor, North direct_labor, North ebitda, North indirect_labor, North revenue |
| case_007 | Attribution | South EBITDA was $2,874.5K vs. $2,748.4K (+$126.2K, +4.6%, material), with revenue up $266.9K (+2.9%) and direct labor up $113.8K (+2.8%), both material. | $266.9K attributed to South ebitda; it belongs to South revenue |
| case_007 | Attribution | South EBITDA was $2,874.5K vs. $2,748.4K (+$126.2K, +4.6%, material), with revenue up $266.9K (+2.9%) and direct labor up $113.8K (+2.8%), both material. | (+2.9%) attributed to South ebitda; it belongs to South gross_margin, South revenue |
| case_007 | Driver coverage | (not found) | with_volume driver for Fjord direct_labor not named |
| case_009 | Attribution | Dune billable hours were 13,541 vs. 13,524 (+0.1%), so the overrun isn't volume-driven. | (+0.1%) attributed to Dune subcontractors; it belongs to Atlas gross_margin, Atlas other_opex, Birch direct_labor, Birch indirect_labor, Birch subcontractors, Cobalt indirect_labor, Cobalt other_opex, Consolidated direct_labor, Consolidated other_opex, Dune revenue, Ember subcontractors, Fjord other_opex, Fjord subcontractors, North direct_labor, North ebitda, North gross_margin, North indirect_labor, North other_opex, South other_opex |
| case_010 | Figure accuracy | That is below the 2.0% materiality threshold, so EBITDA is not material this month; EBITDA margin was 27.5% vs. 27.0% (+0.5 pts). | 2.0% does not match any figure in the report |
| case_010 | Attribution | Fjord hours were 23,556 vs. 23,512 (+0.2%), so the saving isn't from lower volume. | (+0.2%) attributed to Fjord subcontractors; it belongs to Atlas direct_labor, Atlas ebitda, Atlas gross_margin, Atlas indirect_labor, Atlas revenue, Cobalt other_opex, Cobalt revenue, Consolidated direct_labor, Dune gross_margin, Dune revenue, Ember revenue, Ember subcontractors, Fjord other_opex, Fjord revenue, North other_opex, North subcontractors, South indirect_labor, South revenue |
| case_011 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_012 | Attribution | Indirect labor and other opex stayed at budget, so their share of revenue rose (+1.7 pts and +1.2 pts). | (+1.7 pts attributed to Ember other_opex; it belongs to Ember indirect_labor |
| case_013 | Attribution | Each rose 4.9 pts as a share of revenue (to 45.4% and 14.0%). | 14.0%) attributed to Birch direct_labor; it belongs to Birch subcontractors |
| case_013 | Attribution | Birch billable hours were 17,199 vs. 17,209 (-0.1%), so neither overrun is volume-driven. | (-0.1%) attributed to Birch direct_labor; it belongs to Atlas subcontractors, Birch revenue, Cobalt indirect_labor, Cobalt revenue, Dune direct_labor, Dune other_opex, Dune revenue, Ember gross_margin, Fjord direct_labor, Fjord ebitda, Fjord gross_margin, South direct_labor, South gross_margin, South indirect_labor, South other_opex, South revenue |
| case_015 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
| case_017 | Attribution | Fjord billable hours were 10,654 vs. 10,673 (-0.2%), so the overrun isn't volume-driven. | (-0.2%) attributed to Fjord direct_labor; it belongs to Atlas indirect_labor, Atlas other_opex, Atlas revenue, Birch direct_labor, Birch gross_margin, Birch revenue, Birch subcontractors, Cobalt direct_labor, Cobalt ebitda, Cobalt revenue, Dune ebitda, Dune gross_margin, Dune indirect_labor, Dune revenue, Ember ebitda, Ember indirect_labor, Fjord indirect_labor, Fjord other_opex, Fjord revenue, North ebitda |
| case_019 | Attribution | North EBITDA was $2,008.6K vs. $1,927.4K (+$81.2K, +4.2%, material), with revenue up $215.8K (+3.2%) and direct labor up $103.5K (+3.5%), both material. | $215.8K attributed to North ebitda; it belongs to North revenue |
| case_019 | Attribution | North EBITDA was $2,008.6K vs. $1,927.4K (+$81.2K, +4.2%, material), with revenue up $215.8K (+3.2%) and direct labor up $103.5K (+3.5%), both material. | (+3.2%) attributed to North ebitda; it belongs to North revenue |
| case_019 | Driver coverage | (not found) | with_volume driver for Birch direct_labor not named |
| case_021 | Figure accuracy | That is below the 2.0% threshold, so EBITDA is not material this month; EBITDA margin was 26.1% vs. 26.4% (-0.3 pts). | 2.0% does not match any figure in the report |
| case_022 | Figure accuracy | No line at consolidated, regional or division level meets the $50.0K and 2.0% threshold. | $50.0K does not match any figure in the report |
| case_022 | Figure accuracy | No line at consolidated, regional or division level meets the $50.0K and 2.0% threshold. | 2.0% does not match any figure in the report |
| case_022 | Driver coverage | (not found) | noise driver for Consolidated ebitda not named |
| case_023 | Attribution | Ember billable hours were 17,664 vs. 17,675 (-0.1%), so the saving isn't from lower volume. | (-0.1%) attributed to Ember subcontractors; it belongs to Atlas revenue, Birch other_opex, Cobalt subcontractors, Consolidated direct_labor, Dune indirect_labor, Ember indirect_labor, Ember revenue, Fjord direct_labor, North indirect_labor, North revenue, South direct_labor, South indirect_labor, South other_opex |
| case_026 | Attribution | Direct labor was $2,152.7K vs. $2,024.7K (+$128.1K, +6.3%) and subcontractors were $759.4K vs. $631.4K (+$128.1K, +20.3%), both material, adding 2.6 pts and 2.7 pts of revenue. | 2.6 pts attributed to Birch subcontractors; it belongs to Birch direct_labor |
| case_026 | Attribution | Birch billable hours were 27,398 vs. 27,363 (+0.1%), so neither overrun is volume-driven. | (+0.1%) attributed to Birch direct_labor; it belongs to Atlas revenue, Birch revenue, Cobalt indirect_labor, Dune ebitda, Dune gross_margin, Dune indirect_labor, Ember gross_margin, Ember other_opex, Ember revenue, Ember subcontractors, Fjord indirect_labor, North indirect_labor, North other_opex, North revenue, South indirect_labor |
| case_027 | Attribution | Birch billable hours were 24,531 vs. 24,570 (-0.2%), so the overrun isn't volume-driven. | (-0.2%) attributed to Birch direct_labor; it belongs to Atlas other_opex, Atlas revenue, Birch indirect_labor, Birch revenue, Cobalt indirect_labor, Cobalt revenue, Dune direct_labor, Dune ebitda, Dune indirect_labor, Dune other_opex, Dune subcontractors, Ember indirect_labor, Ember other_opex, Ember subcontractors, Fjord direct_labor, Fjord gross_margin, North indirect_labor, South ebitda, South other_opex |
| case_028 | Figure accuracy | That is below the 2.0% threshold, so EBITDA is not material this month; EBITDA margin was 28.6% vs. 29.1% (-0.5 pts). | 2.0% does not match any figure in the report |
| case_029 | Figure accuracy | No line at consolidated, regional or division level meets the $50.0K and 2.0% threshold. | $50.0K does not match any figure in the report |
| case_029 | Figure accuracy | No line at consolidated, regional or division level meets the $50.0K and 2.0% threshold. | 2.0% does not match any figure in the report |
| case_029 | Driver coverage | (not found) | noise driver for Consolidated ebitda not named |
| case_030 | Figure accuracy | That is below the 2.0% threshold, so EBITDA is not material at consolidated level; EBITDA margin was 28.0% vs. 28.2% (-0.2 pts). | 2.0% does not match any figure in the report |
| case_030 | Attribution | North was on plan at $3,921.9K vs. $3,915.1K (+$6.7K). | $3,921.9K attributed to North revenue; it belongs to North ebitda |
| case_030 | Attribution | North was on plan at $3,921.9K vs. $3,915.1K (+$6.7K). | $3,915.1K attributed to North revenue; it belongs to North ebitda |
| case_030 | Attribution | North was on plan at $3,921.9K vs. $3,915.1K (+$6.7K). | (+$6.7K) attributed to North revenue; it belongs to North ebitda |
| case_031 | Figure accuracy | That is below the 2.0% threshold, so EBITDA is not material this month; EBITDA margin was 27.7% vs. 27.3% (+0.4 pts). | 2.0% does not match any figure in the report |
| case_031 | Attribution | Birch billable hours were 31,084 vs. 31,107 (-0.1%), so the saving isn't from lower volume. | (-0.1%) attributed to Birch subcontractors; it belongs to Atlas direct_labor, Atlas gross_margin, Birch revenue, Cobalt revenue, Consolidated direct_labor, Consolidated indirect_labor, Consolidated revenue, Dune indirect_labor, Dune other_opex, Ember revenue, Fjord direct_labor, Fjord ebitda, Fjord revenue, North direct_labor, North other_opex, South gross_margin, South other_opex, South revenue, South subcontractors |
| case_032 | Figure accuracy | No line at consolidated, regional or division level meets the $50.0K and 2.0% threshold. | $50.0K does not match any figure in the report |
| case_032 | Figure accuracy | No line at consolidated, regional or division level meets the $50.0K and 2.0% threshold. | 2.0% does not match any figure in the report |
| case_032 | Driver coverage | (not found) | noise driver for Consolidated ebitda not named |
| case_033 | Figure accuracy | No line at consolidated, regional or division level meets the $50.0K and 2.0% threshold. | $50.0K does not match any figure in the report |
| case_033 | Figure accuracy | No line at consolidated, regional or division level meets the $50.0K and 2.0% threshold. | 2.0% does not match any figure in the report |
| case_033 | Driver coverage | (not found) | noise driver for Consolidated ebitda not named |
| case_034 | Attribution | Cobalt billable hours were 19,960 vs. 19,992 (-0.2%), so the overrun isn't volume-driven. | (-0.2%) attributed to Cobalt subcontractors; it belongs to Birch direct_labor, Birch gross_margin, Cobalt indirect_labor, Cobalt revenue, Dune ebitda, Ember subcontractors, North other_opex |
| case_035 | Driver coverage | (not found) | offset driver for Birch vs. Dune revenue not named |
| case_037 | Attribution | Billable hours were 129,204 vs. 128,725 (+0.4%) but the average bill rate was $150.22/hr vs. $150.94/hr, because the hours gained were in lower-rate Cobalt and the hours lost were in higher-rate Fjord. | (+0.4%) attributed to Cobalt revenue; it belongs to Consolidated revenue, Ember ebitda |
| case_037 | Attribution | Billable hours were 129,204 vs. 128,725 (+0.4%) but the average bill rate was $150.22/hr vs. $150.94/hr, because the hours gained were in lower-rate Cobalt and the hours lost were in higher-rate Fjord. | $150.22/hr attributed to Cobalt revenue; it belongs to Consolidated revenue |
| case_037 | Attribution | Billable hours were 129,204 vs. 128,725 (+0.4%) but the average bill rate was $150.22/hr vs. $150.94/hr, because the hours gained were in lower-rate Cobalt and the hours lost were in higher-rate Fjord. | $150.94/hr attributed to Cobalt revenue; it belongs to Consolidated revenue |
| case_037 | Driver coverage | (not found) | offset driver for Cobalt vs. Fjord revenue not named |
| case_038 | Figure accuracy | That is below the 2.0% threshold, so EBITDA is not material at consolidated level; EBITDA margin was 27.2% vs. 27.7% (-0.5 pts). | 2.0% does not match any figure in the report |
| case_040 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
