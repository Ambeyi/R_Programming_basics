# Panel Retention Audit

Track participation across ordered survey waves with a standalone Python command-line tool. The project describes coverage, adjacent-wave retention and returning participants using aggregate CSV reports.

## Features

- Explicit wave ordering, including waves with no observations.
- Baseline-cohort coverage and first-seen participant counts.
- Adjacent-wave retention, absences and additions.
- Returning participants after a gap in observation.
- Binary participation patterns with aggregate counts.
- Duplicate participant-wave validation and eight unit tests.

## Run

Requires Python 3.10+ and only the standard library. From this directory:

```bash
python run.py examples/synthetic_panel.csv --waves W1 W2 W3 W4
python -m unittest -v
```

Use `--output another-directory` to choose where reports are written. Matching output filenames are overwritten. Input rows may arrive in any order; the `--waves` argument defines chronological order.

## Synthetic demonstration

The example contains six fictional participants and 15 observations across four waves. It is not an extract from a real survey.

| Wave | Observed | Baseline observed | Baseline coverage | Returning |
| --- | ---: | ---: | ---: | ---: |
| W1 | 4 | 4 | 100% | 0 |
| W2 | 4 | 3 | 75% | 0 |
| W3 | 3 | 2 | 50% | 1 |
| W4 | 4 | 3 | 75% | 1 |

Baseline coverage can increase when participants return. Adjacent-wave retention is 75%, 50% and 66.67%, respectively. A participant absent at one wave is not necessarily a permanent dropout.

## Files

- `audit.py`: aggregation and input validation.
- `run.py`: CSV command-line interface.
- `examples/synthetic_panel.csv`: fictional demonstration records.
- `results/`: coverage, transitions and pattern reports.
- `test_audit.py`: eight unit tests.
- [Methods](METHODS.md): definitions and interpretation.
- [Data dictionary](DATA_DICTIONARY.md): input and output fields.

Tests cover retention, re-entry, empty baselines, duplicates, invalid inputs and row-order invariance. An independent pandas check reproduces the example coverage and transition counts.
