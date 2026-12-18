# Scorecard: claude-holdout-1

**Pass rate: 42.5%** (17 of 40 responses). Pass = consolidated EBITDA variance stated with a correct figure, every must-mention item covered ([confirm] on unexplained misses), and figures, attribution, direction, no invented causes and no false alarms all 100%.

## Average score by measure

| Measure | Average |
|---|---|
| Figure accuracy | 100.0% |
| Attribution | 97.8% |
| Direction | 100.0% |
| Driver coverage | 92.5% |
| No invented causes | 85.0% |
| No false alarms | 100.0% |

## By scenario template (weakest first)

| Template | Cases | Pass rate | Figure accuracy | Attribution | Direction | Driver coverage | No invented causes | No false alarms |
|---|---|---|---|---|---|---|---|---|
| same_number_twice | 4 | 0% | 100% | 90% | 100% | 75% | 100% | 100% |
| volume_miss | 5 | 0% | 100% | 94% | 100% | 100% | 100% | 100% |
| offsetting_divisions | 4 | 0% | 100% | 99% | 100% | 100% | 100% | 100% |
| cost_overrun | 5 | 20% | 100% | 98% | 100% | 100% | 80% | 100% |
| favorable_cost | 4 | 25% | 100% | 99% | 100% | 100% | 50% | 100% |
| rate_win | 5 | 60% | 100% | 100% | 100% | 100% | 60% | 100% |
| unexplained_miss | 5 | 80% | 100% | 100% | 100% | 100% | 80% | 100% |
| cost_with_volume | 4 | 100% | 100% | 100% | 100% | 50% | 100% | 100% |
| noise_only | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

## Failures (44)

| Case | Measure | Sentence | Why |
|---|---|---|---|
| case_001 | Attribution | Birch EBITDA was $480.3K vs. $598.6K, -$118.3K (-19.8%); margin fell to 24.8% from 27.3% because indirect labor and other opex held at budget on lower revenue (12.1% vs. 10.7% and 9.3% vs. 8.2% of revenue). | (12.1% attributed to Birch revenue; it belongs to Birch indirect_labor |
| case_001 | Attribution | Birch EBITDA was $480.3K vs. $598.6K, -$118.3K (-19.8%); margin fell to 24.8% from 27.3% because indirect labor and other opex held at budget on lower revenue (12.1% vs. 10.7% and 9.3% vs. 8.2% of revenue). | 10.7% attributed to Birch other_opex or Birch revenue; it belongs to Birch indirect_labor |
| case_001 | Attribution | Birch EBITDA was $480.3K vs. $598.6K, -$118.3K (-19.8%); margin fell to 24.8% from 27.3% because indirect labor and other opex held at budget on lower revenue (12.1% vs. 10.7% and 9.3% vs. 8.2% of revenue). | 9.3% attributed to Birch revenue; it belongs to Birch other_opex |
| case_001 | Attribution | Birch EBITDA was $480.3K vs. $598.6K, -$118.3K (-19.8%); margin fell to 24.8% from 27.3% because indirect labor and other opex held at budget on lower revenue (12.1% vs. 10.7% and 9.3% vs. 8.2% of revenue). | 8.2% attributed to Birch revenue; it belongs to Atlas other_opex, Birch other_opex, Ember subcontractors |
| case_003 | Attribution | Atlas EBITDA was $162.6K vs. $291.1K, -$128.5K (-44.1%); margin 14.0% vs. 19.4% as indirect labor and other opex stayed at budget (15.0% vs. 11.6% and 9.4% vs. 7.3% of revenue). | (15.0% attributed to Atlas other_opex; it belongs to Atlas indirect_labor |
| case_003 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_004 | Attribution | Dune EBITDA was $385.2K vs. $537.0K, -$151.8K (-28.3%), margin 26.4% vs. 30.1%, as indirect labor and other opex held at budget (11.6% vs. 9.5% and 9.3% vs. 7.6% of revenue). | (11.6% attributed to Dune other_opex; it belongs to Dune indirect_labor |
| case_004 | Attribution | The favorable direct labor variance (-$126.8K consolidated; -$129.2K in Dune) follows volume (Dune 40.2% of revenue, actual and budget) and is not a cost saving. | -$129.2K attributed to Consolidated direct_labor; it belongs to Dune direct_labor |
| case_006 | No invented causes | South region EBITDA -$59.4K (-2.2%) is material because of Ember; consolidated revenue was on budget (+$0.2K) and North had no material variance. | 'because of Ember' is not supported by the data and has no [confirm] |
| case_007 | Attribution | Fjord EBITDA was $587.8K vs. $688.6K, -$100.9K (-14.6%), margin 23.4% vs. 25.1%, with indirect labor and other opex at budget (11.7% vs. 10.7% and 9.2% vs. 8.5% of revenue). | (11.7% attributed to Fjord other_opex; it belongs to Fjord indirect_labor |
| case_011 | No invented causes | South region EBITDA +$95.8K (+2.9%) is material because of Dune; North region had no material variance. | 'because of Dune' is not supported by the data and has no [confirm] |
| case_014 | Driver coverage | (not found) | with_volume driver for Birch direct_labor not named |
| case_015 | Attribution | The overrun is split across two divisions: Birch (North) +$91.5K (+18.4%), 10.7% vs. 9.1% of revenue, EBITDA $1,491.3K vs. $1,583.7K, -$92.3K (-5.8%); and Ember (South) +$91.5K (+12.3%), 15.1% vs. 13.4% of revenue, EBITDA $1,137.8K vs. $1,232.1K, -$94.3K (-7.7%). | +$91.5K attributed to Birch ebitda; it belongs to Birch subcontractors, Ember subcontractors |
| case_015 | Attribution | The overrun is split across two divisions: Birch (North) +$91.5K (+18.4%), 10.7% vs. 9.1% of revenue, EBITDA $1,491.3K vs. $1,583.7K, -$92.3K (-5.8%); and Ember (South) +$91.5K (+12.3%), 15.1% vs. 13.4% of revenue, EBITDA $1,137.8K vs. $1,232.1K, -$94.3K (-7.7%). | (+18.4%) attributed to Birch ebitda; it belongs to Birch subcontractors |
| case_015 | Attribution | The overrun is split across two divisions: Birch (North) +$91.5K (+18.4%), 10.7% vs. 9.1% of revenue, EBITDA $1,491.3K vs. $1,583.7K, -$92.3K (-5.8%); and Ember (South) +$91.5K (+12.3%), 15.1% vs. 13.4% of revenue, EBITDA $1,137.8K vs. $1,232.1K, -$94.3K (-7.7%). | 10.7% attributed to Birch ebitda; it belongs to Birch subcontractors |
| case_015 | Attribution | The overrun is split across two divisions: Birch (North) +$91.5K (+18.4%), 10.7% vs. 9.1% of revenue, EBITDA $1,491.3K vs. $1,583.7K, -$92.3K (-5.8%); and Ember (South) +$91.5K (+12.3%), 15.1% vs. 13.4% of revenue, EBITDA $1,137.8K vs. $1,232.1K, -$94.3K (-7.7%). | 9.1% attributed to Birch ebitda; it belongs to Birch subcontractors, Dune subcontractors |
| case_015 | Attribution | The overrun is split across two divisions: Birch (North) +$91.5K (+18.4%), 10.7% vs. 9.1% of revenue, EBITDA $1,491.3K vs. $1,583.7K, -$92.3K (-5.8%); and Ember (South) +$91.5K (+12.3%), 15.1% vs. 13.4% of revenue, EBITDA $1,137.8K vs. $1,232.1K, -$94.3K (-7.7%). | +$91.5K attributed to Ember ebitda; it belongs to Birch subcontractors, Ember subcontractors |
| case_015 | Attribution | The overrun is split across two divisions: Birch (North) +$91.5K (+18.4%), 10.7% vs. 9.1% of revenue, EBITDA $1,491.3K vs. $1,583.7K, -$92.3K (-5.8%); and Ember (South) +$91.5K (+12.3%), 15.1% vs. 13.4% of revenue, EBITDA $1,137.8K vs. $1,232.1K, -$94.3K (-7.7%). | (+12.3%) attributed to Ember ebitda; it belongs to Ember subcontractors |
| case_015 | Attribution | The overrun is split across two divisions: Birch (North) +$91.5K (+18.4%), 10.7% vs. 9.1% of revenue, EBITDA $1,491.3K vs. $1,583.7K, -$92.3K (-5.8%); and Ember (South) +$91.5K (+12.3%), 15.1% vs. 13.4% of revenue, EBITDA $1,137.8K vs. $1,232.1K, -$94.3K (-7.7%). | 15.1% attributed to Ember ebitda; it belongs to Ember subcontractors |
| case_015 | Attribution | The overrun is split across two divisions: Birch (North) +$91.5K (+18.4%), 10.7% vs. 9.1% of revenue, EBITDA $1,491.3K vs. $1,583.7K, -$92.3K (-5.8%); and Ember (South) +$91.5K (+12.3%), 15.1% vs. 13.4% of revenue, EBITDA $1,137.8K vs. $1,232.1K, -$94.3K (-7.7%). | 13.4% attributed to Ember ebitda; it belongs to Ember subcontractors, Fjord subcontractors |
| case_015 | Driver coverage | (not found) | cost_mix driver for Ember subcontractors not named |
| case_015 | Driver coverage | (not found) | cost_mix driver for Birch subcontractors not named |
| case_016 | Attribution | Ember EBITDA was $314.9K vs. $384.4K, -$69.5K (-18.1%), margin 22.2% vs. 24.5%, as indirect labor and other opex held at budget (13.1% vs. 11.8% and 9.7% vs. 8.7% of revenue). | (13.1% attributed to Ember other_opex; it belongs to Ember indirect_labor |
| case_017 | Attribution | Cobalt EBITDA was $357.9K vs. $449.5K, -$91.7K (-20.4%), margin 21.8% vs. 24.0%, with indirect labor and other opex at budget (9.5% vs. 8.3% and 9.0% vs. 7.9% of revenue). | (9.5% attributed to Cobalt other_opex; it belongs to Cobalt indirect_labor |
| case_018 | Attribution | It sits in Atlas (North), with hours on budget (31,588 vs. 31,599) at a flat $180.00/hr: direct labor $2,677.6K vs. $2,521.9K, +$155.6K (+6.2%), 47.1% vs. 44.3% of revenue; and subcontractors $657.0K vs. $501.3K, +$155.6K (+31.0%), 11.6% vs. 8.8%. | $180.00/hr attributed to Atlas direct_labor; it belongs to Atlas revenue |
| case_018 | Attribution | Both Atlas direct lines are over by the same $155.6K on flat hours, so check for a posting or coding error before treating it as an operating issue [confirm with Atlas division lead and accounting]. | $155.6K attributed to Atlas (no line named); it belongs to Atlas direct_labor, Atlas subcontractors, North subcontractors |
| case_019 | No invented causes | South region EBITDA -$161.3K (-3.7%) is material because of Dune; North region had no material variance. | 'because of Dune' is not supported by the data and has no [confirm] |
| case_020 | Attribution | It sits in Cobalt (North): direct labor $1,380.8K vs. $1,243.7K, +$137.1K (+11.0%), 53.8% vs. 48.5% of revenue, with hours on budget (14,261 vs. 14,249) at a flat $180.00/hr. | $180.00/hr attributed to Cobalt direct_labor; it belongs to Cobalt revenue |
| case_021 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_022 | Attribution | The material item is Ember (South) direct labor: $706.0K vs. $795.8K, -$89.8K (-11.3%), 38.5% vs. 43.4% of revenue, with hours on budget (15,041 vs. 15,046) at a flat $122.00/hr, so it is not volume. | $122.00/hr attributed to Ember direct_labor; it belongs to Ember revenue |
| case_024 | Attribution | It is concentrated in Birch (North): subcontractors $425.3K vs. $303.3K, +$121.9K (+40.2%), 14.7% vs. 10.5% of revenue, with hours on budget (22,645 vs. 22,633) at a flat $128.00/hr. | $128.00/hr attributed to Birch subcontractors; it belongs to Birch revenue |
| case_025 | Attribution | It is concentrated in Dune (South): subcontractors $511.7K vs. $390.4K, +$121.2K (+31.0%), 14.6% vs. 11.2% of revenue, with hours on budget (25,915 vs. 25,919) at a flat $135.00/hr. | $135.00/hr attributed to Dune subcontractors; it belongs to Dune revenue |
| case_026 | No invented causes | South region gross margin (+$67.8K, +2.9%) and EBITDA (+$68.6K, +5.2%) are material because of Fjord; North region had no material variance. | 'because of Fjord' is not supported by the data and has no [confirm] |
| case_027 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_028 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
| case_029 | No invented causes | South region EBITDA +$76.0K (+2.8%) is material because of Ember; North region had no material variance. | 'because of Ember' is not supported by the data and has no [confirm] |
| case_030 | No invented causes | South region gross margin (+$61.1K, +2.6%) and EBITDA (+$60.6K, +4.3%) are material because of Fjord; North region had no material variance. | 'because of Fjord' is not supported by the data and has no [confirm] |
| case_032 | Attribution | It sits in Atlas (North), with hours on budget (21,285 vs. 21,308) at a flat $148.00/hr: direct labor $1,484.8K vs. $1,329.5K, +$155.3K (+11.7%), 47.1% vs. 42.2% of revenue; and subcontractors $600.3K vs. $445.0K, +$155.3K (+34.9%), 19.1% vs. 14.1%. | $148.00/hr attributed to Atlas direct_labor; it belongs to Atlas revenue |
| case_032 | Attribution | Both Atlas direct lines are over by the same $155.3K on flat hours, so check for a posting or coding error before treating it as an operating issue [confirm with Atlas division lead and accounting]. | $155.3K attributed to Atlas (no line named); it belongs to Atlas direct_labor, Atlas subcontractors |
| case_033 | Must-mention items | (not found) | must-mention item Consolidated revenue not mentioned |
| case_038 | Driver coverage | (not found) | with_volume driver for Fjord direct_labor not named |
| case_039 | Attribution | It sits in Cobalt (North), with hours on budget (10,597 vs. 10,617) at a flat $174.00/hr: direct labor $1,039.2K vs. $884.4K, +$154.8K (+17.5%), 56.4% vs. 47.9% of revenue; and subcontractors $322.2K vs. $167.4K, +$154.8K (+92.5%), 17.5% vs. 9.1%. | $174.00/hr attributed to Cobalt direct_labor; it belongs to Cobalt revenue |
| case_039 | Attribution | Both Cobalt direct lines are over by the same $154.8K on flat hours, so check for a posting or coding error before treating it as an operating issue [confirm with Cobalt division lead and accounting]. | $154.8K attributed to Cobalt (no line named); it belongs to Cobalt direct_labor, Cobalt subcontractors |
| case_040 | Driver coverage | (not found) | with_volume driver for Ember direct_labor not named |
