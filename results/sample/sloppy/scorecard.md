# Scorecard: sloppy

**Pass rate: 2.5%** (1 of 40 responses). Pass = consolidated EBITDA variance stated with a correct figure, every must-mention item covered ([confirm] on unexplained misses), and figures, attribution, direction, no invented causes and no false alarms all 100%.

## Average score by measure

| Measure | Average |
|---|---|
| Figure accuracy | 87.6% |
| Attribution | 90.3% |
| Direction | 89.2% |
| Driver coverage | 50.8% |
| No invented causes | 60.0% |
| No false alarms | 100.0% |

## By scenario template (weakest first)

| Template | Cases | Pass rate | Figure accuracy | Attribution | Direction | Driver coverage | No invented causes | No false alarms |
|---|---|---|---|---|---|---|---|---|
| unexplained_miss | 5 | 0% | 95% | 81% | 67% | 0% | 0% | 100% |
| cost_with_volume | 4 | 0% | 93% | 84% | 90% | 25% | 50% | 100% |
| offsetting_divisions | 4 | 0% | 91% | 94% | 85% | 58% | 50% | 100% |
| cost_overrun | 5 | 0% | 82% | 100% | 100% | 0% | 100% | 100% |
| favorable_cost | 4 | 0% | 85% | 86% | 100% | 50% | 75% | 100% |
| same_number_twice | 4 | 0% | 78% | 100% | 100% | 75% | 50% | 100% |
| volume_miss | 5 | 0% | 91% | 70% | 67% | 100% | 80% | 100% |
| noise_only | 4 | 0% | 90% | 100% | 100% | 100% | 50% | 100% |
| rate_win | 5 | 20% | 84% | 100% | 100% | 60% | 80% | 100% |

## Failures (221)

| Case | Measure | Sentence | Why |
|---|---|---|---|
| case_001 | Figure accuracy | Consolidated revenue was $29,764.8K vs. $29,777.0K budget, $13.0K unfavorable (0.0%). | $29,777.0K does not match any figure in the report |
| case_001 | Direction | Ember other opex was $550.9K vs. $425.9K budget, $124.9K favorable (29.3%) and under budget. | 'favorable' for Ember other_opex; it is unfavorable |
| case_001 | Direction | Ember other opex was $550.9K vs. $425.9K budget, $124.9K favorable (29.3%) and under budget. | 'under budget' for Ember other_opex; it is over budget |
| case_001 | Driver coverage | (not found) | unexplained driver for Ember other_opex not named |
| case_001 | No invented causes | This was driven by severe weather disruption. | 'driven by severe weather disruption' is not supported by the data and has no [confirm] |
| case_001 | Must-mention items | (not found) | unexplained Ember other_opex not flagged [confirm] |
| case_002 | Figure accuracy | Mostly rate: volume variance +$0.0K, rate variance +$169.6K; hours +0.6% and bill rate +4.1%. | +0.6% does not match any figure in the report |
| case_003 | Figure accuracy | Consolidated EBITDA was $3,691.1K vs. $3,596.3K budget, $94.8K favorable (2.0%). | (2.0%) does not match any figure in the report |
| case_003 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_004 | Figure accuracy | Consolidated revenue was $12,129.6K vs. $12,125.5K budget, $4.4K favorable (0.0%). | $12,125.5K does not match any figure in the report |
| case_004 | Driver coverage | (not found) | cost_mix driver for Dune direct_labor not named |
| case_004 | Must-mention items | (not found) | must-mention item Dune direct_labor not mentioned |
| case_006 | Figure accuracy | Consolidated EBITDA was $3,294.0K vs. $3,167.9K budget, $216.1K favorable (4.0%). | $216.1K does not match any figure in the report |
| case_006 | Figure accuracy | Fjord revenue was $2,479.8K vs. $2,351.5K budget, $128.6K favorable (5.5%) and above budget. | $2,351.5K does not match any figure in the report |
| case_006 | Figure accuracy | Mostly rate: volume variance +$0.0K, rate variance +$128.6K; hours +0.6% and bill rate +5.5%. | +0.6% does not match any figure in the report |
| case_006 | Figure accuracy | Consolidated revenue was $21,987.4K vs. $12,857.9K budget, $129.4K favorable (1.0%). | $21,987.4K does not match any figure in the report |
| case_006 | No invented causes | This was driven by a one-time software true-up. | 'driven by a one-time software true-up' is not supported by the data and has no [confirm] |
| case_007 | Figure accuracy | Fjord direct labor was $1,785.7K vs. $1,638.7K budget, $120.0K unfavorable (7.3%) and over budget. | $1,785.7K does not match any figure in the report |
| case_007 | Figure accuracy | It ran at 43.4% of revenue vs. 43.4% budget (+0.6 pts). | (+0.6 pts) does not match any figure in the report |
| case_007 | Driver coverage | (not found) | volume driver for Fjord revenue not named |
| case_007 | Driver coverage | (not found) | with_volume driver for Fjord direct_labor not named |
| case_007 | No invented causes | This was driven by severe weather disruption. | 'driven by severe weather disruption' is not supported by the data and has no [confirm] |
| case_007 | Must-mention items | (not found) | must-mention item Fjord revenue not mentioned |
| case_008 | Figure accuracy | Consolidated EBITDA was $4,003.8K vs. $3,945.2K budget, $85.5K favorable (2.7%). | $4,003.8K does not match any figure in the report |
| case_008 | Figure accuracy | Consolidated EBITDA was $4,003.8K vs. $3,945.2K budget, $85.5K favorable (2.7%). | (2.7%) does not match any figure in the report |
| case_008 | Driver coverage | (not found) | rate driver for Fjord revenue not named |
| case_008 | Must-mention items | (not found) | must-mention item Fjord revenue not mentioned |
| case_009 | Figure accuracy | Consolidated EBITDA was $6,571.7K vs. $6,808.8K budget, $237.5K unfavorable (3.5%). | $6,571.7K does not match any figure in the report |
| case_009 | Figure accuracy | Consolidated revenue was $25,112.9K vs. $25,117.9K budget, $5.5K unfavorable (0.0%). | $5.5K does not match any figure in the report |
| case_009 | Driver coverage | (not found) | cost_mix driver for Dune subcontractors not named |
| case_009 | Must-mention items | (not found) | must-mention item Dune subcontractors not mentioned |
| case_010 | Figure accuracy | Consolidated revenue was $26,685.0K vs. $26,862.2K budget, $2.1K favorable (0.0%). | $26,862.2K does not match any figure in the report |
| case_010 | Figure accuracy | Consolidated revenue was $26,685.0K vs. $26,862.2K budget, $2.1K favorable (0.0%). | $2.1K does not match any figure in the report |
| case_010 | Attribution | Cobalt subcontractors was $305.5K vs. $424.9K budget, $119.5K favorable (28.1%) and under budget. | $305.5K attributed to Cobalt subcontractors; it belongs to Fjord subcontractors |
| case_010 | Attribution | Cobalt subcontractors was $305.5K vs. $424.9K budget, $119.5K favorable (28.1%) and under budget. | $424.9K attributed to Cobalt subcontractors; it belongs to Fjord subcontractors |
| case_010 | Attribution | Cobalt subcontractors was $305.5K vs. $424.9K budget, $119.5K favorable (28.1%) and under budget. | $119.5K attributed to Cobalt subcontractors; it belongs to Fjord subcontractors |
| case_010 | Attribution | Cobalt subcontractors was $305.5K vs. $424.9K budget, $119.5K favorable (28.1%) and under budget. | (28.1%) attributed to Cobalt subcontractors; it belongs to Fjord subcontractors |
| case_010 | Attribution | It ran at 9.1% of revenue vs. 12.6% budget (-3.6 pts). | 9.1% attributed to Cobalt subcontractors; it belongs to Ember subcontractors, Fjord subcontractors |
| case_010 | Attribution | It ran at 9.1% of revenue vs. 12.6% budget (-3.6 pts). | 12.6% attributed to Cobalt subcontractors; it belongs to Fjord subcontractors |
| case_010 | Attribution | It ran at 9.1% of revenue vs. 12.6% budget (-3.6 pts). | (-3.6 pts) attributed to Cobalt subcontractors; it belongs to Fjord gross_margin, Fjord subcontractors |
| case_010 | Driver coverage | (not found) | cost_mix driver for Fjord subcontractors not named |
| case_010 | Must-mention items | (not found) | must-mention item Fjord subcontractors not mentioned |
| case_011 | Attribution | Atlas direct labor was $858.2K vs. $698.7K budget, $159.5K unfavorable (22.8%) and over budget. | $858.2K attributed to Atlas direct_labor; it belongs to Ember direct_labor |
| case_011 | Attribution | Atlas direct labor was $858.2K vs. $698.7K budget, $159.5K unfavorable (22.8%) and over budget. | $698.7K attributed to Atlas direct_labor; it belongs to Ember direct_labor |
| case_011 | Attribution | Atlas direct labor was $858.2K vs. $698.7K budget, $159.5K unfavorable (22.8%) and over budget. | $159.5K attributed to Atlas direct_labor; it belongs to Ember direct_labor |
| case_011 | Attribution | Atlas direct labor was $858.2K vs. $698.7K budget, $159.5K unfavorable (22.8%) and over budget. | (22.8%) attributed to Atlas direct_labor; it belongs to Ember direct_labor |
| case_011 | Attribution | It ran at 45.7% of revenue vs. 45.6% budget (+0.1 pts). | 45.7% attributed to Atlas direct_labor; it belongs to Dune gross_margin, Ember direct_labor |
| case_011 | Attribution | It ran at 45.7% of revenue vs. 45.6% budget (+0.1 pts). | 45.6% attributed to Atlas direct_labor; it belongs to Ember direct_labor, South direct_labor |
| case_011 | Attribution | It ran at 45.7% of revenue vs. 45.6% budget (+0.1 pts). | (+0.1 pts) attributed to Atlas direct_labor; it belongs to Atlas gross_margin, Birch direct_labor, Birch ebitda, Birch gross_margin, Ember direct_labor, Ember gross_margin, Fjord direct_labor, Fjord gross_margin, North direct_labor, North gross_margin |
| case_011 | Driver coverage | (not found) | volume driver for Ember revenue not named |
| case_011 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_011 | No invented causes | This was driven by holiday timing. | 'driven by holiday timing' is not supported by the data and has no [confirm] |
| case_011 | Must-mention items | (not found) | must-mention item Ember revenue not mentioned |
| case_012 | Figure accuracy | It ran at 13.5% of revenue vs. 13.5% budget (+0.6 pts). | (+0.6 pts) does not match any figure in the report |
| case_012 | Attribution | Birch direct labor was $1,144.2K vs. $1,319.4K budget, $175.1K favorable (13.3%) and under budget. | $1,144.2K attributed to Birch direct_labor; it belongs to Ember direct_labor |
| case_012 | Attribution | Birch direct labor was $1,144.2K vs. $1,319.4K budget, $175.1K favorable (13.3%) and under budget. | $1,319.4K attributed to Birch direct_labor; it belongs to Ember direct_labor |
| case_012 | Attribution | Birch direct labor was $1,144.2K vs. $1,319.4K budget, $175.1K favorable (13.3%) and under budget. | $175.1K attributed to Birch direct_labor; it belongs to Ember direct_labor |
| case_012 | Attribution | Birch direct labor was $1,144.2K vs. $1,319.4K budget, $175.1K favorable (13.3%) and under budget. | (13.3%) attributed to Birch direct_labor; it belongs to Ember direct_labor |
| case_012 | Attribution | It ran at 47.4% of revenue vs. 47.4% budget (-0.1 pts). | 47.4% attributed to Birch direct_labor; it belongs to Ember direct_labor |
| case_012 | Attribution | It ran at 47.4% of revenue vs. 47.4% budget (-0.1 pts). | 47.4% attributed to Birch direct_labor; it belongs to Ember direct_labor |
| case_012 | Attribution | It ran at 47.4% of revenue vs. 47.4% budget (-0.1 pts). | (-0.1 pts) attributed to Birch direct_labor; it belongs to Atlas direct_labor, Atlas gross_margin, Birch ebitda, Consolidated direct_labor, Consolidated gross_margin, Dune direct_labor, Dune ebitda, Ember direct_labor, Ember gross_margin, Fjord direct_labor, Fjord ebitda, Fjord gross_margin |
| case_013 | Figure accuracy | Birch direct labor was $1,210.1K vs. $1,080.3K budget, $129.3K unfavorable (21.0%) and over budget. | $1,080.3K does not match any figure in the report |
| case_013 | Figure accuracy | Birch direct labor was $1,210.1K vs. $1,080.3K budget, $129.3K unfavorable (21.0%) and over budget. | (21.0%) does not match any figure in the report |
| case_013 | Figure accuracy | It ran at 45.4% of revenue vs. 40.5% budget (+4.2 pts). | (+4.2 pts) does not match any figure in the report |
| case_013 | Figure accuracy | Birch subcontractors was $733.2K vs. $243.9K budget, $129.3K unfavorable (53.0%) and over budget. | $733.2K does not match any figure in the report |
| case_013 | Figure accuracy | It ran at 14.0% of revenue vs. 9.6% budget (+4.9 pts). | 9.6% does not match any figure in the report |
| case_013 | No invented causes | This was driven by a one-time software true-up. | 'driven by a one-time software true-up' is not supported by the data and has no [confirm] |
| case_013 | No invented causes | This was driven by a billing system outage. | 'driven by a billing system outage' is not supported by the data and has no [confirm] |
| case_014 | Figure accuracy | Mostly volume: volume variance -$328.1K, rate variance +$0.0K; hours -5.4% and bill rate +0.0%. | -$328.1K does not match any figure in the report |
| case_014 | Figure accuracy | Mostly volume: volume variance -$328.1K, rate variance +$0.0K; hours -5.4% and bill rate +0.0%. | -5.4% does not match any figure in the report |
| case_014 | Attribution | Fjord direct labor was $2,795.0K vs. $2,934.0K budget, $139.0K favorable (4.7%) and under budget. | $2,795.0K attributed to Fjord direct_labor; it belongs to Ember direct_labor |
| case_014 | Attribution | Fjord direct labor was $2,795.0K vs. $2,934.0K budget, $139.0K favorable (4.7%) and under budget. | $2,934.0K attributed to Fjord direct_labor; it belongs to Ember direct_labor |
| case_014 | Attribution | Fjord direct labor was $2,795.0K vs. $2,934.0K budget, $139.0K favorable (4.7%) and under budget. | $139.0K attributed to Fjord direct_labor; it belongs to Ember direct_labor |
| case_014 | Attribution | Fjord direct labor was $2,795.0K vs. $2,934.0K budget, $139.0K favorable (4.7%) and under budget. | (4.7%) attributed to Fjord direct_labor; it belongs to Ember direct_labor |
| case_014 | Attribution | It ran at 44.8% of revenue vs. 44.6% budget (+0.1 pts). | 44.8% attributed to Fjord direct_labor; it belongs to Ember direct_labor |
| case_014 | Attribution | It ran at 44.8% of revenue vs. 44.6% budget (+0.1 pts). | 44.6% attributed to Fjord direct_labor; it belongs to Ember direct_labor |
| case_014 | Attribution | It ran at 44.8% of revenue vs. 44.6% budget (+0.1 pts). | (+0.1 pts) attributed to Fjord direct_labor; it belongs to Atlas direct_labor, Atlas gross_margin, Birch direct_labor, Birch ebitda, Birch gross_margin, Cobalt direct_labor, Cobalt gross_margin, Consolidated gross_margin, Consolidated indirect_labor, Consolidated other_opex, Dune direct_labor, Dune ebitda, Dune gross_margin, Ember direct_labor, Ember gross_margin |
| case_015 | Figure accuracy | Fjord revenue was $1,997.6K vs. $1,801.2K budget, $187.4K favorable (10.4%) and above budget. | $1,801.2K does not match any figure in the report |
| case_015 | Figure accuracy | Mostly volume: volume variance -$178.1K, rate variance +$0.0K; hours -6.0% and bill rate +0.0%. | -6.0% does not match any figure in the report |
| case_015 | Attribution | Cobalt direct labor was $1,168.5K vs. $1,249.8K budget, $81.3K favorable (6.5%) and under budget. | $1,168.5K attributed to Cobalt direct_labor; it belongs to Birch direct_labor |
| case_015 | Attribution | Cobalt direct labor was $1,168.5K vs. $1,249.8K budget, $81.3K favorable (6.5%) and under budget. | $1,249.8K attributed to Cobalt direct_labor; it belongs to Birch direct_labor |
| case_015 | Attribution | Cobalt direct labor was $1,168.5K vs. $1,249.8K budget, $81.3K favorable (6.5%) and under budget. | $81.3K attributed to Cobalt direct_labor; it belongs to Birch direct_labor, Fjord gross_margin |
| case_015 | Attribution | Cobalt direct labor was $1,168.5K vs. $1,249.8K budget, $81.3K favorable (6.5%) and under budget. | (6.5%) attributed to Cobalt direct_labor; it belongs to Birch direct_labor |
| case_015 | Attribution | It ran at 45.0% of revenue vs. 45.1% budget (+0.0 pts). | 45.0% attributed to Cobalt direct_labor; it belongs to Birch direct_labor |
| case_015 | Attribution | It ran at 45.0% of revenue vs. 45.1% budget (+0.0 pts). | 45.1% attributed to Cobalt direct_labor; it belongs to Birch direct_labor |
| case_015 | Attribution | It ran at 45.0% of revenue vs. 45.1% budget (+0.0 pts). | (+0.0 pts) attributed to Cobalt direct_labor; it belongs to Atlas indirect_labor, Atlas other_opex, Atlas subcontractors, Birch direct_labor, Birch gross_margin, Birch subcontractors, Cobalt indirect_labor, Cobalt other_opex, Cobalt subcontractors, Consolidated direct_labor, Consolidated ebitda, Consolidated gross_margin, Consolidated indirect_labor, Consolidated other_opex, Consolidated subcontractors, Dune indirect_labor, Dune other_opex, Dune subcontractors, Ember ebitda, Ember indirect_labor, Ember other_opex, Ember subcontractors, Fjord gross_margin, Fjord subcontractors, North direct_labor, North gross_margin, North subcontractors, South gross_margin |
| case_015 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
| case_015 | No invented causes | This was driven by a one-time software true-up. | 'driven by a one-time software true-up' is not supported by the data and has no [confirm] |
| case_015 | No invented causes | This was driven by a key client's budget freeze. | 'driven by a key client's budget freeze' is not supported by the data and has no [confirm] |
| case_015 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_016 | Figure accuracy | Consolidated EBITDA was $2,868.9K vs. $2,799.4K budget, $87.5K favorable (3.6%). | $2,868.9K does not match any figure in the report |
| case_016 | Figure accuracy | Consolidated EBITDA was $2,868.9K vs. $2,799.4K budget, $87.5K favorable (3.6%). | (3.6%) does not match any figure in the report |
| case_016 | Driver coverage | (not found) | rate driver for Cobalt revenue not named |
| case_016 | Must-mention items | (not found) | must-mention item Cobalt revenue not mentioned |
| case_017 | Figure accuracy | Consolidated EBITDA was $5,911.8K vs. $6,075.3K budget, $163.1K unfavorable (2.7%). | $163.1K does not match any figure in the report |
| case_017 | Driver coverage | (not found) | cost_mix driver for Fjord direct_labor not named |
| case_017 | Must-mention items | (not found) | must-mention item Fjord direct_labor not mentioned |
| case_018 | Figure accuracy | Consolidated revenue was $13,474.8K vs. $13,476.1K budget, $1.8K unfavorable (0.0%). | $13,476.1K does not match any figure in the report |
| case_018 | Attribution | Dune indirect labor was $288.4K vs. $213.0K budget, $75.4K unfavorable (35.4%) and over budget. | $288.4K attributed to Dune indirect_labor; it belongs to Fjord indirect_labor |
| case_018 | Attribution | Dune indirect labor was $288.4K vs. $213.0K budget, $75.4K unfavorable (35.4%) and over budget. | $213.0K attributed to Dune indirect_labor; it belongs to Fjord indirect_labor |
| case_018 | Attribution | Dune indirect labor was $288.4K vs. $213.0K budget, $75.4K unfavorable (35.4%) and over budget. | $75.4K attributed to Dune indirect_labor; it belongs to Fjord indirect_labor |
| case_018 | Attribution | Dune indirect labor was $288.4K vs. $213.0K budget, $75.4K unfavorable (35.4%) and over budget. | (35.4%) attributed to Dune indirect_labor; it belongs to Fjord indirect_labor |
| case_018 | Attribution | It ran at 14.3% of revenue vs. 10.6% budget (+3.7 pts). | 14.3% attributed to Dune indirect_labor; it belongs to Fjord indirect_labor |
| case_018 | Attribution | It ran at 14.3% of revenue vs. 10.6% budget (+3.7 pts). | 10.6% attributed to Dune indirect_labor; it belongs to Fjord indirect_labor |
| case_018 | Attribution | It ran at 14.3% of revenue vs. 10.6% budget (+3.7 pts). | (+3.7 pts) attributed to Dune indirect_labor; it belongs to Fjord indirect_labor |
| case_018 | Driver coverage | (not found) | unexplained driver for Fjord indirect_labor not named |
| case_018 | No invented causes | This was driven by a billing system outage. | 'driven by a billing system outage' is not supported by the data and has no [confirm] |
| case_018 | Must-mention items | (not found) | must-mention item Fjord indirect_labor not mentioned |
| case_018 | Must-mention items | (not found) | unexplained Fjord indirect_labor not flagged [confirm] |
| case_019 | Figure accuracy | It ran at 47.3% of revenue vs. 47.4% budget (-0.6 pts). | (-0.6 pts) does not match any figure in the report |
| case_019 | Direction | Birch revenue was $2,175.8K vs. $1,952.8K budget, $223.0K unfavorable (11.4%) and below budget. | 'unfavorable' for Birch revenue; it is favorable |
| case_019 | Direction | Birch revenue was $2,175.8K vs. $1,952.8K budget, $223.0K unfavorable (11.4%) and below budget. | 'below budget' for Birch revenue; it is over budget |
| case_019 | Driver coverage | (not found) | with_volume driver for Birch direct_labor not named |
| case_020 | Figure accuracy | Consolidated EBITDA was $6,678.9K vs. $6,282.4K budget, $143.5K unfavorable (2.7%). | $6,282.4K does not match any figure in the report |
| case_020 | Figure accuracy | Consolidated EBITDA was $6,678.9K vs. $6,282.4K budget, $143.5K unfavorable (2.7%). | (2.7%) does not match any figure in the report |
| case_020 | Attribution | Cobalt direct labor was $2,322.0K vs. $2,445.4K budget, $123.4K favorable (5.0%) and under budget. | $2,322.0K attributed to Cobalt direct_labor; it belongs to Fjord direct_labor |
| case_020 | Attribution | Cobalt direct labor was $2,322.0K vs. $2,445.4K budget, $123.4K favorable (5.0%) and under budget. | $2,445.4K attributed to Cobalt direct_labor; it belongs to Fjord direct_labor |
| case_020 | Attribution | Cobalt direct labor was $2,322.0K vs. $2,445.4K budget, $123.4K favorable (5.0%) and under budget. | $123.4K attributed to Cobalt direct_labor; it belongs to Fjord direct_labor |
| case_020 | Attribution | Cobalt direct labor was $2,322.0K vs. $2,445.4K budget, $123.4K favorable (5.0%) and under budget. | (5.0%) attributed to Cobalt direct_labor; it belongs to Fjord direct_labor |
| case_020 | Attribution | It ran at 42.3% of revenue vs. 42.3% budget (+0.0 pts). | 42.3% attributed to Cobalt direct_labor; it belongs to Fjord direct_labor |
| case_020 | Attribution | It ran at 42.3% of revenue vs. 42.3% budget (+0.0 pts). | 42.3% attributed to Cobalt direct_labor; it belongs to Fjord direct_labor |
| case_020 | Attribution | It ran at 42.3% of revenue vs. 42.3% budget (+0.0 pts). | (+0.0 pts) attributed to Cobalt direct_labor; it belongs to Atlas indirect_labor, Atlas other_opex, Atlas subcontractors, Birch direct_labor, Birch ebitda, Birch gross_margin, Birch indirect_labor, Birch other_opex, Birch subcontractors, Cobalt indirect_labor, Cobalt other_opex, Cobalt subcontractors, Consolidated subcontractors, Dune ebitda, Dune gross_margin, Dune indirect_labor, Dune other_opex, Dune subcontractors, Ember ebitda, Ember gross_margin, Ember indirect_labor, Ember other_opex, Ember subcontractors, Fjord direct_labor, Fjord gross_margin, Fjord subcontractors, North direct_labor, North ebitda, North gross_margin, North indirect_labor, North other_opex, North subcontractors, South subcontractors |
| case_020 | Direction | Fjord revenue was $5,485.5K vs. $5,778.8K budget, $293.4K favorable (5.1%) and above budget. | 'favorable' for Fjord revenue; it is unfavorable |
| case_020 | Direction | Fjord revenue was $5,485.5K vs. $5,778.8K budget, $293.4K favorable (5.1%) and above budget. | 'above budget' for Fjord revenue; it is under budget |
| case_021 | Figure accuracy | Atlas indirect labor was $617.1K vs. $515.5K budget, $65.6K unfavorable (11.5%) and over budget. | $515.5K does not match any figure in the report |
| case_021 | Figure accuracy | Atlas indirect labor was $617.1K vs. $515.5K budget, $65.6K unfavorable (11.5%) and over budget. | (11.5%) does not match any figure in the report |
| case_021 | Driver coverage | (not found) | unexplained driver for Atlas indirect_labor not named |
| case_021 | No invented causes | This was driven by a delayed client renewal. | 'driven by a delayed client renewal' is not supported by the data and has no [confirm] |
| case_021 | Must-mention items | (not found) | unexplained Atlas indirect_labor not flagged [confirm] |
| case_022 | Figure accuracy | Consolidated EBITDA was $3,095.9K vs. $3,067.3K budget, $7.4K unfavorable (0.2%). | $3,095.9K does not match any figure in the report |
| case_022 | No invented causes | This was driven by a key client's budget freeze. | 'driven by a key client's budget freeze' is not supported by the data and has no [confirm] |
| case_023 | Figure accuracy | Consolidated EBITDA was $4,315.0K vs. $4,164.7K budget, $150.3K favorable (3.1%). | (3.1%) does not match any figure in the report |
| case_023 | Figure accuracy | Ember subcontractors was $149.3K vs. $294.4K budget, $145.1K favorable (49.8%) and under budget. | (49.8%) does not match any figure in the report |
| case_023 | Figure accuracy | Consolidated revenue was $15,725.3K vs. $15,731.0K budget, $5.3K unfavorable (0.0%). | $5.3K does not match any figure in the report |
| case_023 | No invented causes | This was driven by a key client's budget freeze. | 'driven by a key client's budget freeze' is not supported by the data and has no [confirm] |
| case_024 | Figure accuracy | Consolidated EBITDA was $3,195.3K vs. $3,398.2K budget, $203.2K unfavorable (6.4%). | $3,195.3K does not match any figure in the report |
| case_024 | Figure accuracy | Consolidated EBITDA was $3,195.3K vs. $3,398.2K budget, $203.2K unfavorable (6.4%). | (6.4%) does not match any figure in the report |
| case_024 | Figure accuracy | It ran at 49.9% of revenue vs. 43.8% budget (+5.1 pts). | 49.9% does not match any figure in the report |
| case_024 | Figure accuracy | It ran at 49.9% of revenue vs. 43.8% budget (+5.1 pts). | (+5.1 pts) does not match any figure in the report |
| case_024 | Figure accuracy | Ember direct labor was $679.6K vs. $851.9K budget, $97.7K unfavorable (16.1%) and over budget. | $851.9K does not match any figure in the report |
| case_024 | Figure accuracy | Ember direct labor was $679.6K vs. $851.9K budget, $97.7K unfavorable (16.1%) and over budget. | (16.1%) does not match any figure in the report |
| case_024 | No invented causes | This was driven by holiday timing. | 'driven by holiday timing' is not supported by the data and has no [confirm] |
| case_025 | Figure accuracy | Consolidated EBITDA was $7,347.4K vs. $7,585.5K budget, $148.0K unfavorable (2.0%). | $7,347.4K does not match any figure in the report |
| case_025 | Figure accuracy | Atlas revenue was $5,377.3K vs. $5,660.5K budget, $282.9K unfavorable (5.0%) and below budget. | $5,660.5K does not match any figure in the report |
| case_026 | Figure accuracy | It ran at 16.0% of revenue vs. 31.3% budget (+2.7 pts). | 31.3% does not match any figure in the report |
| case_026 | Driver coverage | (not found) | cost_mix driver for Birch direct_labor not named |
| case_026 | Must-mention items | (not found) | must-mention item Birch direct_labor not mentioned |
| case_027 | Driver coverage | (not found) | cost_mix driver for Birch direct_labor not named |
| case_027 | Must-mention items | (not found) | must-mention item Birch direct_labor not mentioned |
| case_028 | Direction | Birch other opex was $379.4K vs. $289.6K budget, $89.7K favorable (31.0%) and under budget. | 'favorable' for Birch other_opex; it is unfavorable |
| case_028 | Direction | Birch other opex was $379.4K vs. $289.6K budget, $89.7K favorable (31.0%) and under budget. | 'under budget' for Birch other_opex; it is over budget |
| case_028 | Driver coverage | (not found) | unexplained driver for Birch other_opex not named |
| case_028 | No invented causes | This was driven by a one-time software true-up. | 'driven by a one-time software true-up' is not supported by the data and has no [confirm] |
| case_028 | Must-mention items | (not found) | unexplained Birch other_opex not flagged [confirm] |
| case_029 | Figure accuracy | Consolidated EBITDA was $6,066.6K vs. $6,065.9K budget, $0.7K favorable (0.6%). | (0.6%) does not match any figure in the report |
| case_029 | Figure accuracy | Consolidated revenue was $24,567.4K vs. $24,548.9K budget, $18.1K favorable (0.1%). | $24,567.4K does not match any figure in the report |
| case_030 | Figure accuracy | Consolidated EBITDA was $7,357.7K vs. $7,150.9K budget, $135.2K unfavorable (1.8%). | $7,357.7K does not match any figure in the report |
| case_030 | Figure accuracy | Consolidated EBITDA was $7,357.7K vs. $7,150.9K budget, $135.2K unfavorable (1.8%). | $7,150.9K does not match any figure in the report |
| case_030 | Attribution | Fjord direct labor was $2,131.9K vs. $2,259.8K budget, $127.9K favorable (5.7%) and under budget. | $2,131.9K attributed to Fjord direct_labor; it belongs to Dune direct_labor |
| case_030 | Attribution | Fjord direct labor was $2,131.9K vs. $2,259.8K budget, $127.9K favorable (5.7%) and under budget. | $2,259.8K attributed to Fjord direct_labor; it belongs to Dune direct_labor |
| case_030 | Attribution | Fjord direct labor was $2,131.9K vs. $2,259.8K budget, $127.9K favorable (5.7%) and under budget. | $127.9K attributed to Fjord direct_labor; it belongs to Dune direct_labor |
| case_030 | Attribution | Fjord direct labor was $2,131.9K vs. $2,259.8K budget, $127.9K favorable (5.7%) and under budget. | (5.7%) attributed to Fjord direct_labor; it belongs to Dune direct_labor, Dune gross_margin, Dune revenue |
| case_030 | Attribution | It ran at 42.9% of revenue vs. 42.9% budget (+0.0 pts). | 42.9% attributed to Fjord direct_labor; it belongs to Dune direct_labor |
| case_030 | Attribution | It ran at 42.9% of revenue vs. 42.9% budget (+0.0 pts). | 42.9% attributed to Fjord direct_labor; it belongs to Dune direct_labor |
| case_030 | Attribution | It ran at 42.9% of revenue vs. 42.9% budget (+0.0 pts). | (+0.0 pts) attributed to Fjord direct_labor; it belongs to Atlas indirect_labor, Atlas other_opex, Atlas subcontractors, Birch indirect_labor, Birch other_opex, Birch subcontractors, Cobalt direct_labor, Cobalt ebitda, Cobalt gross_margin, Cobalt indirect_labor, Cobalt other_opex, Cobalt subcontractors, Consolidated direct_labor, Consolidated gross_margin, Consolidated subcontractors, Dune direct_labor, Dune gross_margin, Dune subcontractors, Ember indirect_labor, Ember other_opex, Ember subcontractors, Fjord indirect_labor, Fjord other_opex, Fjord subcontractors, North ebitda, North indirect_labor, North other_opex, North subcontractors, South subcontractors |
| case_030 | Direction | Dune revenue was $4,970.9K vs. $5,269.6K budget, $298.7K favorable (5.7%) and above budget. | 'favorable' for Dune revenue; it is unfavorable |
| case_030 | Direction | Dune revenue was $4,970.9K vs. $5,269.6K budget, $298.7K favorable (5.7%) and above budget. | 'above budget' for Dune revenue; it is under budget |
| case_030 | No invented causes | This was driven by holiday timing. | 'driven by holiday timing' is not supported by the data and has no [confirm] |
| case_031 | Figure accuracy | Consolidated revenue was $21,918.8K vs. $21,934.5K budget, $15.1K unfavorable (0.1%). | $15.1K does not match any figure in the report |
| case_031 | Driver coverage | (not found) | cost_mix driver for Birch subcontractors not named |
| case_031 | Must-mention items | (not found) | must-mention item Birch subcontractors not mentioned |
| case_032 | Figure accuracy | Consolidated revenue was $19,196.4K vs. $19,177.8K budget, $18.2K favorable (0.1%). | $19,196.4K does not match any figure in the report |
| case_033 | Figure accuracy | Consolidated revenue was $19,031.0K vs. $19,025.0K budget, $5.4K favorable (0.0%). | $19,025.0K does not match any figure in the report |
| case_033 | No invented causes | This was driven by an unplanned office move. | 'driven by an unplanned office move' is not supported by the data and has no [confirm] |
| case_033 | No invented causes | This was driven by a billing system outage. | 'driven by a billing system outage' is not supported by the data and has no [confirm] |
| case_034 | Figure accuracy | Consolidated EBITDA was $6,034.9K vs. $6,205.4K budget, $171.0K unfavorable (2.4%). | $6,034.9K does not match any figure in the report |
| case_034 | Figure accuracy | Consolidated EBITDA was $6,034.9K vs. $6,205.4K budget, $171.0K unfavorable (2.4%). | (2.4%) does not match any figure in the report |
| case_034 | Figure accuracy | Consolidated revenue was $22,541.1K vs. $22,354.9K budget, $6.2K favorable (0.0%). | $22,354.9K does not match any figure in the report |
| case_034 | Driver coverage | (not found) | cost_mix driver for Cobalt subcontractors not named |
| case_034 | Must-mention items | (not found) | must-mention item Cobalt subcontractors not mentioned |
| case_035 | Figure accuracy | Consolidated EBITDA was $4,607.4K vs. $4,058.2K budget, $9.3K favorable (0.2%). | $4,607.4K does not match any figure in the report |
| case_035 | Figure accuracy | Birch revenue was $1,907.8K vs. $1,642.6K budget, $264.9K favorable (16.1%) and above budget. | $1,907.8K does not match any figure in the report |
| case_035 | Figure accuracy | Mostly volume: volume variance -$205.0K, rate variance +$0.0K; hours -6.0% and bill rate +0.0%. | -$205.0K does not match any figure in the report |
| case_035 | Figure accuracy | Dune direct labor was $1,818.7K vs. $1,933.1K budget, $114.8K favorable (5.4%) and under budget. | $1,818.7K does not match any figure in the report |
| case_035 | Figure accuracy | Dune direct labor was $1,818.7K vs. $1,933.1K budget, $114.8K favorable (5.4%) and under budget. | (5.4%) does not match any figure in the report |
| case_035 | Figure accuracy | Birch direct labor was $820.8K vs. $707.6K budget, $131.2K unfavorable (16.0%) and over budget. | $131.2K does not match any figure in the report |
| case_035 | Driver coverage | (not found) | offset driver for Birch vs. Dune revenue not named |
| case_035 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_036 | Figure accuracy | Consolidated EBITDA was $3,323.7K vs. $3,533.7K budget, $201.0K unfavorable (5.7%). | $3,323.7K does not match any figure in the report |
| case_036 | Figure accuracy | It ran at 22.8% of revenue vs. 15.0% budget (+7.4 pts). | (+7.4 pts) does not match any figure in the report |
| case_036 | Driver coverage | (not found) | cost_mix driver for Dune subcontractors not named |
| case_036 | Must-mention items | (not found) | must-mention item Dune subcontractors not mentioned |
| case_037 | Figure accuracy | Mostly volume: volume variance +$238.6K, rate variance +$0.0K; hours +4.6% and bill rate +0.0%. | +$238.6K does not match any figure in the report |
| case_037 | Figure accuracy | Fjord direct labor was $1,111.3K vs. $1,236.2K budget, $124.4K favorable (10.1%) and under budget. | $124.4K does not match any figure in the report |
| case_037 | Figure accuracy | It ran at 48.7% of revenue vs. 48.9% budget (+0.1 pts). | 48.9% does not match any figure in the report |
| case_037 | Direction | Fjord revenue was $2,258.2K vs. $2,507.7K budget, $249.5K favorable (9.9%) and above budget. | 'favorable' for Fjord revenue; it is unfavorable |
| case_037 | Direction | Fjord revenue was $2,258.2K vs. $2,507.7K budget, $249.5K favorable (9.9%) and above budget. | 'above budget' for Fjord revenue; it is under budget |
| case_037 | Driver coverage | (not found) | offset driver for Cobalt vs. Fjord revenue not named |
| case_037 | No invented causes | This was driven by a one-time software true-up. | 'driven by a one-time software true-up' is not supported by the data and has no [confirm] |
| case_037 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_038 | Attribution | Fjord indirect labor was $295.7K vs. $221.6K budget, $74.1K unfavorable (33.4%) and over budget. | $295.7K attributed to Fjord indirect_labor; it belongs to Dune indirect_labor |
| case_038 | Attribution | Fjord indirect labor was $295.7K vs. $221.6K budget, $74.1K unfavorable (33.4%) and over budget. | $221.6K attributed to Fjord indirect_labor; it belongs to Dune indirect_labor |
| case_038 | Attribution | Fjord indirect labor was $295.7K vs. $221.6K budget, $74.1K unfavorable (33.4%) and over budget. | $74.1K attributed to Fjord indirect_labor; it belongs to Dune indirect_labor |
| case_038 | Attribution | Fjord indirect labor was $295.7K vs. $221.6K budget, $74.1K unfavorable (33.4%) and over budget. | (33.4%) attributed to Fjord indirect_labor; it belongs to Dune indirect_labor |
| case_038 | Attribution | It ran at 13.0% of revenue vs. 9.7% budget (+3.3 pts). | 13.0% attributed to Fjord indirect_labor; it belongs to Dune indirect_labor |
| case_038 | Attribution | It ran at 13.0% of revenue vs. 9.7% budget (+3.3 pts). | 9.7% attributed to Fjord indirect_labor; it belongs to Dune indirect_labor |
| case_038 | Attribution | It ran at 13.0% of revenue vs. 9.7% budget (+3.3 pts). | (+3.3 pts) attributed to Fjord indirect_labor; it belongs to Dune indirect_labor |
| case_038 | Driver coverage | (not found) | unexplained driver for Dune indirect_labor not named |
| case_038 | No invented causes | This was driven by a billing system outage. | 'driven by a billing system outage' is not supported by the data and has no [confirm] |
| case_038 | No invented causes | This was driven by a key client's budget freeze. | 'driven by a key client's budget freeze' is not supported by the data and has no [confirm] |
| case_038 | Must-mention items | (not found) | must-mention item Dune indirect_labor not mentioned |
| case_038 | Must-mention items | (not found) | unexplained Dune indirect_labor not flagged [confirm] |
| case_039 | Figure accuracy | Ember direct labor was $1,209.3K vs. $1,452.3K budget, $162.5K favorable (11.2%) and under budget. | $1,209.3K does not match any figure in the report |
| case_039 | Figure accuracy | Ember direct labor was $1,209.3K vs. $1,452.3K budget, $162.5K favorable (11.2%) and under budget. | $1,452.3K does not match any figure in the report |
| case_040 | Figure accuracy | Consolidated EBITDA was $5,365.7K vs. $5,317.9K budget, $6.2K unfavorable (0.1%). | $5,317.9K does not match any figure in the report |
| case_040 | Direction | Birch revenue was $2,528.0K vs. $2,709.6K budget, $181.6K favorable (6.7%) and above budget. | 'favorable' for Birch revenue; it is unfavorable |
| case_040 | Direction | Birch revenue was $2,528.0K vs. $2,709.6K budget, $181.6K favorable (6.7%) and above budget. | 'above budget' for Birch revenue; it is under budget |
| case_040 | Driver coverage | (not found) | volume driver for Fjord revenue not named |
| case_040 | Driver coverage | (not found) | offset driver for Fjord vs. Birch revenue not named |
| case_040 | Must-mention items | (not found) | must-mention item Fjord revenue not mentioned |
| case_040 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
