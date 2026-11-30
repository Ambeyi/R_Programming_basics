# Data dictionary

## Inputs

One observation per CSV row. Select a numeric rating column with `--rating` and categorical columns with `--features`. Unique headers and consistent row widths are required. Rating bounds are not imposed: users should validate the intended survey range before running. Additional columns are ignored.

The included `profiles.csv` is synthetic: `Price` has Low/High levels, `Format` has Bar/Drink levels, and `Rating` contains fictional scores. No real customer records are included.

## groups.csv

| Field | Definition |
|---|---|
| feature / level | Selected column and exact category label |
| n | Usable observations in the category |
| mean / median | Rating location summaries |
| sd | Sample standard deviation; blank for singleton groups |
| minimum / maximum | Observed rating endpoints |
| difference_from_overall | Group mean minus feature-specific overall mean |

## effects.csv

| Field | Definition |
|---|---|
| feature | Selected categorical column |
| input_rows | All input observations |
| usable_rows / excluded_rows | Feature-specific inclusion counts |
| missing_rating_rows | Rows with blank ratings |
| missing_feature_rows | Rows with blank values of this feature |
| levels | Number of categories with usable ratings |
| overall_mean | Mean of usable ratings for this feature |
| eta_squared | Fraction of observed variation between categories |

Blank output statistics mean undefined, not zero. Counts of missing rating and feature rows overlap when both fields are missing.
