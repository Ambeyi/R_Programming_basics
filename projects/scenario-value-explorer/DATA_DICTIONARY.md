# Data dictionary

## Input CSV

| Column | Meaning |
|---|---|
| scenario | Shared scenario identifier |
| alternative | Option being compared |
| cost | Finite numeric cost in a consistent unit |
| benefit | Finite numeric benefit, with higher values preferable |

Every scenario must contain exactly the same alternatives. No missing values are imputed. Headers must be unique and CSV row widths must match. Additional columns are ignored. The example contains four fictional paired scenarios for Alpha and Beta.

## detail.csv

| Column | Meaning |
|---|---|
| weight | Value assigned to one unit of benefit |
| scenario / alternative | Paired scenario and option identifiers |
| net_value | Weight × benefit − cost |
| win_share | One for a sole winner, split equally for tied winners, zero otherwise |
| regret | Maximum net value in the scenario minus this option's value |

## summary.csv

| Column | Meaning |
|---|---|
| weight / alternative | Valuation weight and option |
| scenarios | Number of equally weighted paired scenarios |
| mean_net_value | Arithmetic mean of scenario net values |
| win_share | Mean of scenario win shares |
| mean_regret | Arithmetic mean of scenario regrets |
| best_expected_value | Whether this alternative maximises mean net value |

Output files are replaced on each run. Scenario-level outputs preserve labels and calculated values; keep private inputs and outputs outside public repositories.
