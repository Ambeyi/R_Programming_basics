# Categorical Rating Profiler

Explore how numeric product ratings vary across categorical attributes. The workflow produces category summaries, missing-data counts and descriptive eta-squared statistics in reproducible CSV reports.

## Features

- Profile multiple attributes in one command.
- Group counts, means, medians, sample SDs and observed ranges.
- Differences from the overall mean on each attribute's usable sample.
- Feature-specific exclusion counts and between-category variation summaries.
- Validation of CSV headers, row widths and finite numeric ratings.
- Synthetic example data, saved results and nine automated tests.

## Run

Requires Python 3.10+ with no external packages. From this directory:

```bash
python run.py examples/profiles.csv --rating Rating --features Price Format --output results
python -m unittest -v
```

Replace the example path and column names to analyse your own data. Existing output files are overwritten. Keep confidential inputs outside the repository.

## Example results

The synthetic example has 11 rows. Price and Format each have 9 usable ratings, on different subsets. Low-price profiles average **7.2**, compared with **5.0** for high-price profiles. Price eta squared is **0.6914**; Format eta squared is **0.1500**.

These fictional results demonstrate the calculations. They are marginal descriptive associations, not adjusted attribute effects or evidence of customer preferences in a population.

See [group summaries](results/groups.csv) and [effect summaries](results/effects.csv).

## Files

| File | Purpose |
|---|---|
| profiler.py | Statistical calculations and input validation |
| run.py | CSV command-line workflow |
| test_profiler.py | Known-result and edge-case tests |
| examples/profiles.csv | Fictional product ratings |
| results/ | Reproducible demonstration outputs |
| [METHODS.md](METHODS.md) | Calculations, missing-data policy and interpretation |
| [DATA_DICTIONARY.md](DATA_DICTIONARY.md) | Input and output definitions |
| requirements.txt | Runtime dependency note |

The example summaries and eta-squared values were independently reconciled using pandas group means and sums of squares.
