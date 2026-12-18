# Scorecard: holdout-sloppy

**Pass rate: 2.5%** (1 of 40 responses). Pass = consolidated EBITDA variance stated with a correct figure, every must-mention item covered ([confirm] on unexplained misses), and figures, attribution, direction, no invented causes and no false alarms all 100%.

## Average score by measure

| Measure | Average |
|---|---|
| Figure accuracy | 89.1% |
| Attribution | 87.7% |
| Direction | 84.7% |
| Driver coverage | 42.5% |
| No invented causes | 55.0% |
| No false alarms | 100.0% |

## By scenario template (weakest first)

| Template | Cases | Pass rate | Figure accuracy | Attribution | Direction | Driver coverage | No invented causes | No false alarms |
|---|---|---|---|---|---|---|---|---|
| unexplained_miss | 5 | 0% | 91% | 91% | 67% | 0% | 60% | 100% |
| favorable_cost | 4 | 0% | 87% | 74% | 75% | 50% | 25% | 100% |
| cost_with_volume | 4 | 0% | 96% | 80% | 73% | 38% | 25% | 100% |
| same_number_twice | 4 | 0% | 96% | 70% | 67% | 62% | 50% | 100% |
| volume_miss | 5 | 0% | 90% | 87% | 92% | 20% | 60% | 100% |
| offsetting_divisions | 4 | 0% | 90% | 93% | 83% | 50% | 50% | 100% |
| cost_overrun | 5 | 0% | 78% | 89% | 100% | 60% | 60% | 100% |
| noise_only | 4 | 0% | 88% | 100% | 100% | 100% | 50% | 100% |
| rate_win | 5 | 20% | 90% | 100% | 100% | 20% | 100% | 100% |

## Failures (242)

| Case | Measure | Sentence | Why |
|---|---|---|---|
| case_001 | Figure accuracy | Birch revenue was $1,936.8K vs. $2,912.4K budget, $255.6K unfavorable (11.7%) and below budget. | $2,912.4K does not match any figure in the report |
| case_001 | Direction | Birch direct labor was $813.4K vs. $919.9K budget, $106.6K unfavorable (11.6%) and over budget. | 'unfavorable' for Birch direct_labor; it is favorable |
| case_001 | Direction | Birch direct labor was $813.4K vs. $919.9K budget, $106.6K unfavorable (11.6%) and over budget. | 'over budget' for Birch direct_labor; it is under budget |
| case_001 | No invented causes | This was driven by severe weather disruption. | 'driven by severe weather disruption' is not supported by the data and has no [confirm] |
| case_002 | Figure accuracy | It ran at 8.8% of revenue vs. 6.2% budget (+2.2 pts). | 6.2% does not match any figure in the report |
| case_002 | Driver coverage | (not found) | unexplained driver for Birch other_opex not named |
| case_002 | Must-mention items | (not found) | unexplained Birch other_opex not flagged [confirm] |
| case_003 | Figure accuracy | Consolidated EBITDA was $3,874.3K vs. $3,838.6K budget, $8.7K favorable (0.8%). | $3,874.3K does not match any figure in the report |
| case_003 | Figure accuracy | Consolidated EBITDA was $3,874.3K vs. $3,838.6K budget, $8.7K favorable (0.8%). | (0.8%) does not match any figure in the report |
| case_003 | Figure accuracy | Fjord revenue was $3,829.3K vs. $3,579.0K budget, $313.4K favorable (8.8%) and above budget. | $3,829.3K does not match any figure in the report |
| case_003 | Figure accuracy | It ran at 49.4% of revenue vs. 94.4% budget (+0.0 pts). | 94.4% does not match any figure in the report |
| case_003 | Figure accuracy | It ran at 40.9% of revenue vs. 40.8% budget (+0.6 pts). | (+0.6 pts) does not match any figure in the report |
| case_003 | Driver coverage | (not found) | offset driver for Fjord vs. Atlas revenue not named |
| case_003 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_004 | Figure accuracy | Dune direct labor was $586.1K vs. $715.9K budget, $129.2K favorable (18.0%) and under budget. | $586.1K does not match any figure in the report |
| case_004 | Figure accuracy | It ran at 40.5% of revenue vs. 40.2% budget (+0.0 pts). | 40.5% does not match any figure in the report |
| case_004 | Driver coverage | (not found) | volume driver for Dune revenue not named |
| case_004 | Must-mention items | (not found) | must-mention item Dune revenue not mentioned |
| case_006 | Figure accuracy | Consolidated EBITDA was $7,092.9K vs. $7,144.9K budget, $25.0K unfavorable (0.7%). | $25.0K does not match any figure in the report |
| case_006 | Figure accuracy | Ember direct labor was $2,755.2K vs. $2,689.6K budget, $66.1K unfavorable (2.5%) and over budget. | $2,689.6K does not match any figure in the report |
| case_006 | Figure accuracy | It ran at 46.7% of revenue vs. 54.1% budget (+1.2 pts). | 46.7% does not match any figure in the report |
| case_006 | Figure accuracy | It ran at 46.7% of revenue vs. 54.1% budget (+1.2 pts). | 54.1% does not match any figure in the report |
| case_006 | No invented causes | This was driven by a one-time software true-up. | 'driven by a one-time software true-up' is not supported by the data and has no [confirm] |
| case_007 | Figure accuracy | It ran at 41.7% of revenue vs. 41.7% budget (+0.4 pts). | (+0.4 pts) does not match any figure in the report |
| case_007 | Driver coverage | (not found) | volume driver for Fjord revenue not named |
| case_007 | No invented causes | This was driven by severe weather disruption. | 'driven by severe weather disruption' is not supported by the data and has no [confirm] |
| case_007 | Must-mention items | (not found) | must-mention item Fjord revenue not mentioned |
| case_008 | Figure accuracy | Consolidated EBITDA was $6,108.1K vs. $5,827.5K budget, $280.6K favorable (4.4%). | (4.4%) does not match any figure in the report |
| case_008 | Driver coverage | (not found) | rate driver for Atlas revenue not named |
| case_008 | Must-mention items | (not found) | must-mention item Atlas revenue not mentioned |
| case_009 | Figure accuracy | Consolidated EBITDA was $4,982.9K vs. $5,112.1K budget, $129.4K unfavorable (2.5%). | $4,982.9K does not match any figure in the report |
| case_009 | Figure accuracy | Consolidated revenue was $18,811.7K vs. $18,813.3K budget, $1.8K unfavorable (0.0%). | $1.8K does not match any figure in the report |
| case_009 | Driver coverage | (not found) | cost_mix driver for Fjord subcontractors not named |
| case_009 | Must-mention items | (not found) | must-mention item Fjord subcontractors not mentioned |
| case_010 | Figure accuracy | Consolidated gross margin was $6,280.5K vs. $6,284.5K budget, $4.0K unfavorable (0.6%). | (0.6%) does not match any figure in the report |
| case_010 | No invented causes | This was driven by an unplanned office move. | 'driven by an unplanned office move' is not supported by the data and has no [confirm] |
| case_011 | Driver coverage | (not found) | rate driver for Dune revenue not named |
| case_011 | Must-mention items | (not found) | must-mention item Dune revenue not mentioned |
| case_012 | Figure accuracy | Consolidated gross margin was $10,463.5K vs. $10,642.2K budget, $1.3K favorable (0.0%). | $10,463.5K does not match any figure in the report |
| case_012 | No invented causes | This was driven by severe weather disruption. | 'driven by severe weather disruption' is not supported by the data and has no [confirm] |
| case_013 | Figure accuracy | Dune subcontractors was $346.9K vs. $514.4K budget, $167.9K favorable (23.6%) and under budget. | $514.4K does not match any figure in the report |
| case_013 | Figure accuracy | Dune subcontractors was $346.9K vs. $514.4K budget, $167.9K favorable (23.6%) and under budget. | (23.6%) does not match any figure in the report |
| case_013 | Figure accuracy | It ran at 10.0% of revenue vs. 14.8% budget (-4.1 pts). | (-4.1 pts) does not match any figure in the report |
| case_013 | Figure accuracy | Consolidated revenue was $25,242.6K vs. $25,237.5K budget, $5.7K favorable (0.0%). | $5.7K does not match any figure in the report |
| case_013 | No invented causes | This was driven by a one-time software true-up. | 'driven by a one-time software true-up' is not supported by the data and has no [confirm] |
| case_013 | No invented causes | This was driven by a billing system outage. | 'driven by a billing system outage' is not supported by the data and has no [confirm] |
| case_014 | Figure accuracy | Mostly volume: volume variance +$237.0K, rate variance +$0.0K; hours +11.4% and bill rate +0.0%. | +$237.0K does not match any figure in the report |
| case_014 | Figure accuracy | Mostly volume: volume variance +$237.0K, rate variance +$0.0K; hours +11.4% and bill rate +0.0%. | +11.4% does not match any figure in the report |
| case_014 | Attribution | Fjord direct labor was $1,149.0K vs. $1,033.3K budget, $115.6K unfavorable (11.2%) and over budget. | $1,149.0K attributed to Fjord direct_labor; it belongs to Birch direct_labor |
| case_014 | Attribution | Fjord direct labor was $1,149.0K vs. $1,033.3K budget, $115.6K unfavorable (11.2%) and over budget. | $1,033.3K attributed to Fjord direct_labor; it belongs to Birch direct_labor |
| case_014 | Attribution | Fjord direct labor was $1,149.0K vs. $1,033.3K budget, $115.6K unfavorable (11.2%) and over budget. | $115.6K attributed to Fjord direct_labor; it belongs to Birch direct_labor |
| case_014 | Attribution | Fjord direct labor was $1,149.0K vs. $1,033.3K budget, $115.6K unfavorable (11.2%) and over budget. | (11.2%) attributed to Fjord direct_labor; it belongs to Birch direct_labor |
| case_014 | Attribution | It ran at 48.4% of revenue vs. 48.3% budget (+0.0 pts). | 48.4% attributed to Fjord direct_labor; it belongs to Birch direct_labor |
| case_014 | Attribution | It ran at 48.4% of revenue vs. 48.3% budget (+0.0 pts). | 48.3% attributed to Fjord direct_labor; it belongs to Birch direct_labor |
| case_014 | Attribution | It ran at 48.4% of revenue vs. 48.3% budget (+0.0 pts). | (+0.0 pts) attributed to Fjord direct_labor; it belongs to Atlas direct_labor, Atlas ebitda, Atlas gross_margin, Atlas indirect_labor, Atlas other_opex, Atlas subcontractors, Birch direct_labor, Birch gross_margin, Birch subcontractors, Cobalt direct_labor, Cobalt ebitda, Cobalt gross_margin, Cobalt indirect_labor, Cobalt other_opex, Cobalt subcontractors, Consolidated subcontractors, Dune indirect_labor, Dune other_opex, Dune subcontractors, Ember direct_labor, Ember ebitda, Ember gross_margin, Ember indirect_labor, Ember other_opex, Ember subcontractors, Fjord indirect_labor, Fjord other_opex, Fjord subcontractors, North gross_margin, South indirect_labor, South other_opex, South subcontractors |
| case_014 | Driver coverage | (not found) | with_volume driver for Birch direct_labor not named |
| case_015 | Figure accuracy | Consolidated EBITDA was $7,871.0K vs. $8,050.0K budget, $179.5K unfavorable (2.2%). | $8,050.0K does not match any figure in the report |
| case_015 | Attribution | Atlas subcontractors was $589.7K vs. $498.3K budget, $91.5K unfavorable (18.4%) and over budget. | $589.7K attributed to Atlas subcontractors; it belongs to Birch subcontractors |
| case_015 | Attribution | Atlas subcontractors was $589.7K vs. $498.3K budget, $91.5K unfavorable (18.4%) and over budget. | $498.3K attributed to Atlas subcontractors; it belongs to Birch subcontractors |
| case_015 | Attribution | Atlas subcontractors was $589.7K vs. $498.3K budget, $91.5K unfavorable (18.4%) and over budget. | $91.5K attributed to Atlas subcontractors; it belongs to Birch subcontractors, Ember subcontractors |
| case_015 | Attribution | Atlas subcontractors was $589.7K vs. $498.3K budget, $91.5K unfavorable (18.4%) and over budget. | (18.4%) attributed to Atlas subcontractors; it belongs to Birch subcontractors |
| case_015 | Attribution | It ran at 10.7% of revenue vs. 9.1% budget (+1.7 pts). | 10.7% attributed to Atlas subcontractors; it belongs to Birch subcontractors |
| case_015 | Attribution | It ran at 10.7% of revenue vs. 9.1% budget (+1.7 pts). | 9.1% attributed to Atlas subcontractors; it belongs to Birch subcontractors, Dune subcontractors |
| case_015 | Attribution | It ran at 10.7% of revenue vs. 9.1% budget (+1.7 pts). | (+1.7 pts) attributed to Atlas subcontractors; it belongs to Birch ebitda, Birch subcontractors, Ember ebitda, Ember subcontractors |
| case_015 | Direction | Ember subcontractors was $835.8K vs. $744.3K budget, $91.5K favorable (12.3%) and under budget. | 'favorable' for Ember subcontractors; it is unfavorable |
| case_015 | Direction | Ember subcontractors was $835.8K vs. $744.3K budget, $91.5K favorable (12.3%) and under budget. | 'under budget' for Ember subcontractors; it is over budget |
| case_015 | Driver coverage | (not found) | cost_mix driver for Birch subcontractors not named |
| case_015 | Must-mention items | (not found) | must-mention item Birch subcontractors not mentioned |
| case_016 | Figure accuracy | Consolidated EBITDA was $2,767.0K vs. $2,740.6K budget, $63.6K unfavorable (2.8%). | $2,767.0K does not match any figure in the report |
| case_016 | Figure accuracy | Consolidated EBITDA was $2,767.0K vs. $2,740.6K budget, $63.6K unfavorable (2.8%). | (2.8%) does not match any figure in the report |
| case_016 | Driver coverage | (not found) | volume driver for Ember revenue not named |
| case_016 | Must-mention items | (not found) | must-mention item Ember revenue not mentioned |
| case_017 | Attribution | Ember direct labor was $820.4K vs. $933.0K budget, $112.6K favorable (12.1%) and under budget. | $820.4K attributed to Ember direct_labor; it belongs to Cobalt direct_labor |
| case_017 | Attribution | Ember direct labor was $820.4K vs. $933.0K budget, $112.6K favorable (12.1%) and under budget. | $933.0K attributed to Ember direct_labor; it belongs to Cobalt direct_labor |
| case_017 | Attribution | Ember direct labor was $820.4K vs. $933.0K budget, $112.6K favorable (12.1%) and under budget. | $112.6K attributed to Ember direct_labor; it belongs to Cobalt direct_labor |
| case_017 | Attribution | Ember direct labor was $820.4K vs. $933.0K budget, $112.6K favorable (12.1%) and under budget. | (12.1%) attributed to Ember direct_labor; it belongs to Cobalt direct_labor, Cobalt gross_margin, Cobalt revenue |
| case_017 | Attribution | It ran at 49.9% of revenue vs. 49.9% budget (+0.0 pts). | 49.9% attributed to Ember direct_labor; it belongs to Cobalt direct_labor |
| case_017 | Attribution | It ran at 49.9% of revenue vs. 49.9% budget (+0.0 pts). | 49.9% attributed to Ember direct_labor; it belongs to Cobalt direct_labor |
| case_017 | Attribution | It ran at 49.9% of revenue vs. 49.9% budget (+0.0 pts). | (+0.0 pts) attributed to Ember direct_labor; it belongs to Atlas indirect_labor, Atlas other_opex, Atlas subcontractors, Birch indirect_labor, Birch other_opex, Birch subcontractors, Cobalt direct_labor, Cobalt gross_margin, Cobalt subcontractors, Consolidated subcontractors, Dune indirect_labor, Dune other_opex, Dune subcontractors, Ember ebitda, Ember indirect_labor, Ember other_opex, Ember subcontractors, Fjord indirect_labor, Fjord other_opex, Fjord subcontractors, North subcontractors, South indirect_labor, South other_opex, South subcontractors |
| case_017 | Driver coverage | (not found) | volume driver for Cobalt revenue not named |
| case_017 | Must-mention items | (not found) | must-mention item Cobalt revenue not mentioned |
| case_018 | Attribution | Ember direct labor was $2,677.6K vs. $2,521.9K budget, $155.6K unfavorable (6.2%) and over budget. | $2,677.6K attributed to Ember direct_labor; it belongs to Atlas direct_labor |
| case_018 | Attribution | Ember direct labor was $2,677.6K vs. $2,521.9K budget, $155.6K unfavorable (6.2%) and over budget. | $2,521.9K attributed to Ember direct_labor; it belongs to Atlas direct_labor |
| case_018 | Attribution | Ember direct labor was $2,677.6K vs. $2,521.9K budget, $155.6K unfavorable (6.2%) and over budget. | $155.6K attributed to Ember direct_labor; it belongs to Atlas direct_labor, Atlas subcontractors, North subcontractors |
| case_018 | Attribution | Ember direct labor was $2,677.6K vs. $2,521.9K budget, $155.6K unfavorable (6.2%) and over budget. | (6.2%) attributed to Ember direct_labor; it belongs to Atlas direct_labor |
| case_018 | Attribution | It ran at 47.1% of revenue vs. 44.3% budget (+2.8 pts). | 47.1% attributed to Ember direct_labor; it belongs to Atlas direct_labor |
| case_018 | Attribution | It ran at 47.1% of revenue vs. 44.3% budget (+2.8 pts). | 44.3% attributed to Ember direct_labor; it belongs to Atlas direct_labor, South direct_labor |
| case_018 | Attribution | It ran at 47.1% of revenue vs. 44.3% budget (+2.8 pts). | (+2.8 pts) attributed to Ember direct_labor; it belongs to Atlas direct_labor |
| case_018 | Direction | Atlas subcontractors was $657.0K vs. $501.3K budget, $155.6K favorable (31.0%) and under budget. | 'favorable' for Atlas subcontractors; it is unfavorable |
| case_018 | Direction | Atlas subcontractors was $657.0K vs. $501.3K budget, $155.6K favorable (31.0%) and under budget. | 'under budget' for Atlas subcontractors; it is over budget |
| case_018 | Driver coverage | (not found) | cost_mix driver for Atlas direct_labor not named |
| case_018 | No invented causes | This was driven by a billing system outage. | 'driven by a billing system outage' is not supported by the data and has no [confirm] |
| case_018 | Must-mention items | (not found) | must-mention item Atlas direct_labor not mentioned |
| case_019 | Figure accuracy | Consolidated revenue was $31,226.5K vs. $31,259.6K budget, $33.1K unfavorable (0.5%). | (0.5%) does not match any figure in the report |
| case_019 | Direction | Dune other opex was $397.6K vs. $249.6K budget, $148.1K favorable (59.3%) and under budget. | 'favorable' for Dune other_opex; it is unfavorable |
| case_019 | Direction | Dune other opex was $397.6K vs. $249.6K budget, $148.1K favorable (59.3%) and under budget. | 'under budget' for Dune other_opex; it is over budget |
| case_019 | Driver coverage | (not found) | unexplained driver for Dune other_opex not named |
| case_019 | Must-mention items | (not found) | unexplained Dune other_opex not flagged [confirm] |
| case_020 | Figure accuracy | Consolidated EBITDA was $3,167.8K vs. $3,929.6K budget, $131.8K unfavorable (4.6%). | $3,929.6K does not match any figure in the report |
| case_020 | Figure accuracy | Consolidated EBITDA was $3,167.8K vs. $3,929.6K budget, $131.8K unfavorable (4.6%). | (4.6%) does not match any figure in the report |
| case_020 | Attribution | Birch direct labor was $1,380.8K vs. $1,243.7K budget, $137.1K unfavorable (11.0%) and over budget. | $1,380.8K attributed to Birch direct_labor; it belongs to Cobalt direct_labor |
| case_020 | Attribution | Birch direct labor was $1,380.8K vs. $1,243.7K budget, $137.1K unfavorable (11.0%) and over budget. | $1,243.7K attributed to Birch direct_labor; it belongs to Cobalt direct_labor |
| case_020 | Attribution | Birch direct labor was $1,380.8K vs. $1,243.7K budget, $137.1K unfavorable (11.0%) and over budget. | $137.1K attributed to Birch direct_labor; it belongs to Cobalt direct_labor |
| case_020 | Attribution | Birch direct labor was $1,380.8K vs. $1,243.7K budget, $137.1K unfavorable (11.0%) and over budget. | (11.0%) attributed to Birch direct_labor; it belongs to Cobalt direct_labor |
| case_020 | Attribution | It ran at 53.8% of revenue vs. 48.5% budget (+5.3 pts). | 53.8% attributed to Birch direct_labor; it belongs to Cobalt direct_labor |
| case_020 | Attribution | It ran at 53.8% of revenue vs. 48.5% budget (+5.3 pts). | 48.5% attributed to Birch direct_labor; it belongs to Cobalt direct_labor |
| case_020 | Attribution | It ran at 53.8% of revenue vs. 48.5% budget (+5.3 pts). | (+5.3 pts) attributed to Birch direct_labor; it belongs to Cobalt direct_labor, Cobalt ebitda, Cobalt gross_margin |
| case_020 | Driver coverage | (not found) | cost_mix driver for Cobalt direct_labor not named |
| case_020 | Must-mention items | (not found) | must-mention item Cobalt direct_labor not mentioned |
| case_021 | Figure accuracy | Birch revenue was $2,546.2K vs. $2,767.1K budget, $220.4K unfavorable (8.0%) and below budget. | $220.4K does not match any figure in the report |
| case_021 | Figure accuracy | Mostly volume: volume variance -$202.9K, rate variance +$0.0K; hours -8.0% and bill rate +0.0%. | -$202.9K does not match any figure in the report |
| case_021 | Figure accuracy | It ran at 94.7% of revenue vs. 49.6% budget (+0.6 pts). | 94.7% does not match any figure in the report |
| case_021 | Figure accuracy | It ran at 94.7% of revenue vs. 49.6% budget (+0.6 pts). | (+0.6 pts) does not match any figure in the report |
| case_021 | Driver coverage | (not found) | volume driver for Fjord revenue not named |
| case_021 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
| case_021 | No invented causes | This was driven by a delayed client renewal. | 'driven by a delayed client renewal' is not supported by the data and has no [confirm] |
| case_021 | Must-mention items | (not found) | must-mention item Fjord revenue not mentioned |
| case_021 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_022 | Figure accuracy | Consolidated EBITDA was $6,261.8K vs. $6,145.6K budget, $71.2K favorable (1.2%). | $6,261.8K does not match any figure in the report |
| case_022 | Direction | Ember direct labor was $706.0K vs. $795.8K budget, $89.8K unfavorable (11.3%) and over budget. | 'unfavorable' for Ember direct_labor; it is favorable |
| case_022 | Direction | Ember direct labor was $706.0K vs. $795.8K budget, $89.8K unfavorable (11.3%) and over budget. | 'over budget' for Ember direct_labor; it is under budget |
| case_022 | No invented causes | This was driven by a key client's budget freeze. | 'driven by a key client's budget freeze' is not supported by the data and has no [confirm] |
| case_023 | Figure accuracy | Consolidated EBITDA was $3,323.0K vs. $3,450.4K budget, $127.3K unfavorable (3.2%). | (3.2%) does not match any figure in the report |
| case_023 | Figure accuracy | Fjord indirect labor was $302.5K vs. $175.5K budget, $127.1K unfavorable (72.9%) and over budget. | (72.9%) does not match any figure in the report |
| case_023 | Figure accuracy | Consolidated revenue was $11,867.9K vs. $11,864.0K budget, $3.5K favorable (0.0%). | $3.5K does not match any figure in the report |
| case_023 | Driver coverage | (not found) | unexplained driver for Fjord indirect_labor not named |
| case_023 | No invented causes | This was driven by a key client's budget freeze. | 'driven by a key client's budget freeze' is not supported by the data and has no [confirm] |
| case_023 | Must-mention items | (not found) | unexplained Fjord indirect_labor not flagged [confirm] |
| case_024 | Figure accuracy | Consolidated EBITDA was $3,483.7K vs. $3,599.3K budget, $115.8K unfavorable (3.6%). | $3,483.7K does not match any figure in the report |
| case_024 | Figure accuracy | Consolidated EBITDA was $3,483.7K vs. $3,599.3K budget, $115.8K unfavorable (3.6%). | (3.6%) does not match any figure in the report |
| case_024 | Figure accuracy | It ran at 14.3% of revenue vs. 10.5% budget (+4.8 pts). | 14.3% does not match any figure in the report |
| case_024 | Figure accuracy | It ran at 14.3% of revenue vs. 10.5% budget (+4.8 pts). | (+4.8 pts) does not match any figure in the report |
| case_024 | Figure accuracy | Consolidated revenue was $14,489.8K vs. $14,484.7K budget, $4.8K favorable (0.0%). | $14,489.8K does not match any figure in the report |
| case_024 | No invented causes | This was driven by holiday timing. | 'driven by holiday timing' is not supported by the data and has no [confirm] |
| case_025 | Figure accuracy | Consolidated EBITDA was $3,582.5K vs. $3,972.8K budget, $120.4K unfavorable (3.0%). | $3,582.5K does not match any figure in the report |
| case_025 | Figure accuracy | Dune subcontractors was $511.0K vs. $390.4K budget, $121.2K unfavorable (31.0%) and over budget. | $511.0K does not match any figure in the report |
| case_026 | Figure accuracy | Consolidated revenue was $10,113.3K vs. $10,045.3K budget, $86.1K favorable (0.7%). | $86.1K does not match any figure in the report |
| case_026 | Driver coverage | (not found) | rate driver for Fjord revenue not named |
| case_026 | Must-mention items | (not found) | must-mention item Fjord revenue not mentioned |
| case_027 | Figure accuracy | Atlas revenue was $2,783.1K vs. $2,978.8K budget, $195.6K unfavorable (6.1%) and below budget. | (6.1%) does not match any figure in the report |
| case_027 | Attribution | Cobalt direct labor was $1,290.9K vs. $1,382.7K budget, $91.9K favorable (6.6%) and under budget. | $1,290.9K attributed to Cobalt direct_labor; it belongs to Atlas direct_labor |
| case_027 | Attribution | Cobalt direct labor was $1,290.9K vs. $1,382.7K budget, $91.9K favorable (6.6%) and under budget. | $1,382.7K attributed to Cobalt direct_labor; it belongs to Atlas direct_labor |
| case_027 | Attribution | Cobalt direct labor was $1,290.9K vs. $1,382.7K budget, $91.9K favorable (6.6%) and under budget. | $91.9K attributed to Cobalt direct_labor; it belongs to Atlas direct_labor |
| case_027 | Attribution | Cobalt direct labor was $1,290.9K vs. $1,382.7K budget, $91.9K favorable (6.6%) and under budget. | (6.6%) attributed to Cobalt direct_labor; it belongs to Atlas direct_labor, Atlas other_opex, Atlas revenue |
| case_027 | Attribution | It ran at 46.4% of revenue vs. 46.4% budget (+0.0 pts). | 46.4% attributed to Cobalt direct_labor; it belongs to Atlas direct_labor |
| case_027 | Attribution | It ran at 46.4% of revenue vs. 46.4% budget (+0.0 pts). | 46.4% attributed to Cobalt direct_labor; it belongs to Atlas direct_labor |
| case_027 | Attribution | It ran at 46.4% of revenue vs. 46.4% budget (+0.0 pts). | (+0.0 pts) attributed to Cobalt direct_labor; it belongs to Atlas direct_labor, Atlas subcontractors, Birch ebitda, Birch gross_margin, Birch indirect_labor, Birch other_opex, Birch subcontractors, Cobalt subcontractors, Consolidated direct_labor, Consolidated ebitda, Consolidated gross_margin, Consolidated indirect_labor, Consolidated other_opex, Consolidated subcontractors, Dune indirect_labor, Dune other_opex, Dune subcontractors, Ember indirect_labor, Ember other_opex, Ember subcontractors, Fjord direct_labor, Fjord gross_margin, Fjord indirect_labor, Fjord other_opex, Fjord subcontractors, North indirect_labor, North other_opex, North subcontractors, South indirect_labor, South other_opex, South subcontractors |
| case_027 | Direction | Cobalt direct labor was $1,290.9K vs. $1,382.7K budget, $91.9K favorable (6.6%) and under budget. | 'favorable' for Cobalt direct_labor; it is unfavorable |
| case_027 | Direction | Cobalt direct labor was $1,290.9K vs. $1,382.7K budget, $91.9K favorable (6.6%) and under budget. | 'under budget' for Cobalt direct_labor; it is over budget |
| case_027 | Direction | Cobalt direct labor was $1,642.5K vs. $1,559.9K budget, $82.6K favorable (5.3%) and under budget. | 'favorable' for Cobalt direct_labor; it is unfavorable |
| case_027 | Direction | Cobalt direct labor was $1,642.5K vs. $1,559.9K budget, $82.6K favorable (5.3%) and under budget. | 'under budget' for Cobalt direct_labor; it is over budget |
| case_027 | Driver coverage | (not found) | volume driver for Cobalt revenue not named |
| case_027 | Driver coverage | (not found) | offset driver for Cobalt vs. Atlas revenue not named |
| case_027 | Must-mention items | (not found) | must-mention item Cobalt revenue not mentioned |
| case_027 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_028 | Figure accuracy | Ember direct labor was $1,831.4K vs. $1,707.5K budget, $105.9K unfavorable (6.2%) and over budget. | $1,831.4K does not match any figure in the report |
| case_028 | Direction | Ember revenue was $4,389.9K vs. $4,128.6K budget, $261.2K unfavorable (6.3%) and below budget. | 'unfavorable' for Ember revenue; it is favorable |
| case_028 | Direction | Ember revenue was $4,389.9K vs. $4,128.6K budget, $261.2K unfavorable (6.3%) and below budget. | 'below budget' for Ember revenue; it is over budget |
| case_028 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_028 | No invented causes | This was driven by a one-time software true-up. | 'driven by a one-time software true-up' is not supported by the data and has no [confirm] |
| case_029 | Figure accuracy | Consolidated revenue was $23,838.5K vs. $23,877.8K budget, $5.8K favorable (0.0%). | $23,838.5K does not match any figure in the report |
| case_029 | Attribution | Atlas subcontractors was $198.9K vs. $275.6K budget, $76.7K favorable (27.8%) and under budget. | $198.9K attributed to Atlas subcontractors; it belongs to Ember subcontractors |
| case_029 | Attribution | Atlas subcontractors was $198.9K vs. $275.6K budget, $76.7K favorable (27.8%) and under budget. | $275.6K attributed to Atlas subcontractors; it belongs to Ember subcontractors |
| case_029 | Attribution | Atlas subcontractors was $198.9K vs. $275.6K budget, $76.7K favorable (27.8%) and under budget. | $76.7K attributed to Atlas subcontractors; it belongs to Ember subcontractors |
| case_029 | Attribution | Atlas subcontractors was $198.9K vs. $275.6K budget, $76.7K favorable (27.8%) and under budget. | (27.8%) attributed to Atlas subcontractors; it belongs to Ember subcontractors |
| case_029 | Attribution | It ran at 6.1% of revenue vs. 8.5% budget (-2.4 pts). | 6.1% attributed to Atlas subcontractors; it belongs to Ember subcontractors |
| case_029 | Attribution | It ran at 6.1% of revenue vs. 8.5% budget (-2.4 pts). | 8.5% attributed to Atlas subcontractors; it belongs to Ember subcontractors |
| case_029 | Attribution | It ran at 6.1% of revenue vs. 8.5% budget (-2.4 pts). | (-2.4 pts) attributed to Atlas subcontractors; it belongs to Ember subcontractors |
| case_029 | Driver coverage | (not found) | cost_mix driver for Ember subcontractors not named |
| case_029 | Must-mention items | (not found) | must-mention item Ember subcontractors not mentioned |
| case_030 | Figure accuracy | Consolidated EBITDA was $3,888.7K vs. $3,380.1K budget, $58.1K favorable (1.5%). | $3,888.7K does not match any figure in the report |
| case_030 | Figure accuracy | Consolidated EBITDA was $3,888.7K vs. $3,380.1K budget, $58.1K favorable (1.5%). | $3,380.1K does not match any figure in the report |
| case_030 | Attribution | Dune subcontractors was $81.3K vs. $143.2K budget, $61.9K favorable (43.2%) and under budget. | $81.3K attributed to Dune subcontractors; it belongs to Fjord subcontractors |
| case_030 | Attribution | Dune subcontractors was $81.3K vs. $143.2K budget, $61.9K favorable (43.2%) and under budget. | $143.2K attributed to Dune subcontractors; it belongs to Fjord subcontractors |
| case_030 | Attribution | Dune subcontractors was $81.3K vs. $143.2K budget, $61.9K favorable (43.2%) and under budget. | $61.9K attributed to Dune subcontractors; it belongs to Fjord subcontractors |
| case_030 | Attribution | Dune subcontractors was $81.3K vs. $143.2K budget, $61.9K favorable (43.2%) and under budget. | (43.2%) attributed to Dune subcontractors; it belongs to Fjord subcontractors, North direct_labor |
| case_030 | Attribution | It ran at 5.4% of revenue vs. 9.5% budget (-4.1 pts). | 5.4% attributed to Dune subcontractors; it belongs to Fjord subcontractors |
| case_030 | Attribution | It ran at 5.4% of revenue vs. 9.5% budget (-4.1 pts). | 9.5% attributed to Dune subcontractors; it belongs to Fjord indirect_labor, Fjord subcontractors |
| case_030 | Attribution | It ran at 5.4% of revenue vs. 9.5% budget (-4.1 pts). | (-4.1 pts) attributed to Dune subcontractors; it belongs to Fjord ebitda, Fjord subcontractors |
| case_030 | Driver coverage | (not found) | cost_mix driver for Fjord subcontractors not named |
| case_030 | No invented causes | This was driven by holiday timing. | 'driven by holiday timing' is not supported by the data and has no [confirm] |
| case_030 | Must-mention items | (not found) | must-mention item Fjord subcontractors not mentioned |
| case_031 | Figure accuracy | Consolidated revenue was $18,110.7K vs. $18,095.1K budget, $15.6K favorable (0.6%). | (0.6%) does not match any figure in the report |
| case_031 | Figure accuracy | Consolidated gross margin was $8,025.0K vs. $8,102.5K budget, $12.5K favorable (0.2%). | $8,102.5K does not match any figure in the report |
| case_032 | Attribution | Ember subcontractors was $600.3K vs. $445.0K budget, $155.3K unfavorable (34.9%) and over budget. | $600.3K attributed to Ember subcontractors; it belongs to Atlas subcontractors |
| case_032 | Attribution | Ember subcontractors was $600.3K vs. $445.0K budget, $155.3K unfavorable (34.9%) and over budget. | $445.0K attributed to Ember subcontractors; it belongs to Atlas subcontractors |
| case_032 | Attribution | Ember subcontractors was $600.3K vs. $445.0K budget, $155.3K unfavorable (34.9%) and over budget. | $155.3K attributed to Ember subcontractors; it belongs to Atlas direct_labor, Atlas subcontractors |
| case_032 | Attribution | Ember subcontractors was $600.3K vs. $445.0K budget, $155.3K unfavorable (34.9%) and over budget. | (34.9%) attributed to Ember subcontractors; it belongs to Atlas subcontractors |
| case_032 | Attribution | It ran at 19.1% of revenue vs. 14.1% budget (+4.9 pts). | 19.1% attributed to Ember subcontractors; it belongs to Atlas subcontractors |
| case_032 | Attribution | It ran at 19.1% of revenue vs. 14.1% budget (+4.9 pts). | 14.1% attributed to Ember subcontractors; it belongs to Atlas subcontractors |
| case_032 | Attribution | It ran at 19.1% of revenue vs. 14.1% budget (+4.9 pts). | (+4.9 pts) attributed to Ember subcontractors; it belongs to Atlas subcontractors |
| case_032 | Driver coverage | (not found) | cost_mix driver for Atlas subcontractors not named |
| case_032 | No invented causes | This was driven by a billing system outage. | 'driven by a billing system outage' is not supported by the data and has no [confirm] |
| case_032 | Must-mention items | (not found) | must-mention item Atlas subcontractors not mentioned |
| case_033 | Figure accuracy | Mostly volume: volume variance -$177.1K, rate variance +$0.5K; hours -5.5% and bill rate +0.0%. | +$0.5K does not match any figure in the report |
| case_033 | Figure accuracy | Ember direct labor was $889.0K vs. $830.5K budget, $85.5K unfavorable (10.6%) and over budget. | $830.5K does not match any figure in the report |
| case_033 | Driver coverage | (not found) | offset driver for Ember vs. Dune revenue not named |
| case_033 | No invented causes | This was driven by an unplanned office move. | 'driven by an unplanned office move' is not supported by the data and has no [confirm] |
| case_033 | No invented causes | This was driven by a billing system outage. | 'driven by a billing system outage' is not supported by the data and has no [confirm] |
| case_033 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_034 | Attribution | Birch other opex was $266.5K vs. $133.8K budget, $132.7K unfavorable (99.2%) and over budget. | $266.5K attributed to Birch other_opex; it belongs to Cobalt other_opex |
| case_034 | Attribution | Birch other opex was $266.5K vs. $133.8K budget, $132.7K unfavorable (99.2%) and over budget. | $133.8K attributed to Birch other_opex; it belongs to Cobalt other_opex |
| case_034 | Attribution | Birch other opex was $266.5K vs. $133.8K budget, $132.7K unfavorable (99.2%) and over budget. | $132.7K attributed to Birch other_opex; it belongs to Cobalt other_opex, North other_opex |
| case_034 | Attribution | Birch other opex was $266.5K vs. $133.8K budget, $132.7K unfavorable (99.2%) and over budget. | (99.2%) attributed to Birch other_opex; it belongs to Cobalt other_opex |
| case_034 | Attribution | It ran at 12.2% of revenue vs. 6.1% budget (+6.1 pts). | 12.2% attributed to Birch other_opex; it belongs to Cobalt other_opex |
| case_034 | Attribution | It ran at 12.2% of revenue vs. 6.1% budget (+6.1 pts). | 6.1% attributed to Birch other_opex; it belongs to Cobalt other_opex |
| case_034 | Attribution | It ran at 12.2% of revenue vs. 6.1% budget (+6.1 pts). | (+6.1 pts) attributed to Birch other_opex; it belongs to Cobalt other_opex |
| case_034 | Driver coverage | (not found) | unexplained driver for Cobalt other_opex not named |
| case_034 | No invented causes | This was driven by a delayed client renewal. | 'driven by a delayed client renewal' is not supported by the data and has no [confirm] |
| case_034 | No invented causes | This was driven by severe weather disruption. | 'driven by severe weather disruption' is not supported by the data and has no [confirm] |
| case_034 | Must-mention items | (not found) | must-mention item Cobalt other_opex not mentioned |
| case_034 | Must-mention items | (not found) | unexplained Cobalt other_opex not flagged [confirm] |
| case_035 | Figure accuracy | Consolidated EBITDA was $3,077.3K vs. $3,711.6K budget, $4.3K unfavorable (0.1%). | $3,077.3K does not match any figure in the report |
| case_035 | Figure accuracy | Consolidated gross margin was $6,247.1K vs. $6,253.8K budget, $6.0K unfavorable (0.1%). | $6,247.1K does not match any figure in the report |
| case_036 | Figure accuracy | Consolidated EBITDA was $8,859.4K vs. $8,634.1K budget, $261.4K favorable (3.0%). | $8,859.4K does not match any figure in the report |
| case_036 | Figure accuracy | Consolidated revenue was $35,680.2K vs. $35,446.5K budget, $233.2K favorable (0.7%). | $233.2K does not match any figure in the report |
| case_036 | Driver coverage | (not found) | rate driver for Fjord revenue not named |
| case_036 | Must-mention items | (not found) | must-mention item Fjord revenue not mentioned |
| case_037 | Figure accuracy | Consolidated EBITDA was $5,614.1K vs. $5,764.9K budget, $510.8K unfavorable (2.6%). | $510.8K does not match any figure in the report |
| case_037 | Figure accuracy | Consolidated revenue was $22,804.3K vs. $22,810.2K budget, $5.9K unfavorable (0.4%). | (0.4%) does not match any figure in the report |
| case_037 | Direction | Birch other opex was $341.1K vs. $198.0K budget, $143.1K favorable (72.3%) and under budget. | 'favorable' for Birch other_opex; it is unfavorable |
| case_037 | Direction | Birch other opex was $341.1K vs. $198.0K budget, $143.1K favorable (72.3%) and under budget. | 'under budget' for Birch other_opex; it is over budget |
| case_037 | Driver coverage | (not found) | unexplained driver for Birch other_opex not named |
| case_037 | Must-mention items | (not found) | unexplained Birch other_opex not flagged [confirm] |
| case_038 | Attribution | Atlas direct labor was $994.7K vs. $854.2K budget, $140.5K unfavorable (16.5%) and over budget. | $994.7K attributed to Atlas direct_labor; it belongs to Fjord direct_labor |
| case_038 | Attribution | Atlas direct labor was $994.7K vs. $854.2K budget, $140.5K unfavorable (16.5%) and over budget. | $854.2K attributed to Atlas direct_labor; it belongs to Fjord direct_labor |
| case_038 | Attribution | Atlas direct labor was $994.7K vs. $854.2K budget, $140.5K unfavorable (16.5%) and over budget. | $140.5K attributed to Atlas direct_labor; it belongs to Fjord direct_labor |
| case_038 | Attribution | Atlas direct labor was $994.7K vs. $854.2K budget, $140.5K unfavorable (16.5%) and over budget. | (16.5%) attributed to Atlas direct_labor; it belongs to Fjord direct_labor, Fjord subcontractors |
| case_038 | Attribution | It ran at 43.8% of revenue vs. 43.9% budget (-0.1 pts). | 43.8% attributed to Atlas direct_labor; it belongs to Fjord direct_labor |
| case_038 | Attribution | It ran at 43.8% of revenue vs. 43.9% budget (-0.1 pts). | 43.9% attributed to Atlas direct_labor; it belongs to Fjord direct_labor |
| case_038 | Attribution | It ran at 43.8% of revenue vs. 43.9% budget (-0.1 pts). | (-0.1 pts) attributed to Atlas direct_labor; it belongs to Atlas ebitda, Atlas gross_margin, Birch direct_labor, Birch ebitda, Birch gross_margin, Cobalt direct_labor, Cobalt gross_margin, Dune direct_labor, Dune gross_margin, Ember direct_labor, Fjord direct_labor, Fjord gross_margin |
| case_038 | Driver coverage | (not found) | with_volume driver for Fjord direct_labor not named |
| case_038 | No invented causes | This was driven by a billing system outage. | 'driven by a billing system outage' is not supported by the data and has no [confirm] |
| case_038 | No invented causes | This was driven by a key client's budget freeze. | 'driven by a key client's budget freeze' is not supported by the data and has no [confirm] |
| case_039 | Figure accuracy | Cobalt direct labor was $1,093.2K vs. $884.0K budget, $154.8K unfavorable (17.5%) and over budget. | $1,093.2K does not match any figure in the report |
| case_039 | Figure accuracy | Cobalt direct labor was $1,093.2K vs. $884.0K budget, $154.8K unfavorable (17.5%) and over budget. | $884.0K does not match any figure in the report |
| case_040 | Direction | Ember direct labor was $927.2K vs. $824.3K budget, $102.9K favorable (12.5%) and under budget. | 'favorable' for Ember direct_labor; it is unfavorable |
| case_040 | Direction | Ember direct labor was $927.2K vs. $824.3K budget, $102.9K favorable (12.5%) and under budget. | 'under budget' for Ember direct_labor; it is over budget |
| case_040 | Driver coverage | (not found) | volume driver for Ember revenue not named |
| case_040 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_040 | No invented causes | This was driven by a one-time software true-up. | 'driven by a one-time software true-up' is not supported by the data and has no [confirm] |
| case_040 | Must-mention items | (not found) | must-mention item Ember revenue not mentioned |
