# Data dictionary

## Input CSV

| Column | Meaning |
| --- | --- |
| participant_id | Nonblank identifier; stable across waves |
| wave | Label from the ordered `--waves` list |

Additional columns are ignored. At least one observation is required. At least two waves must be declared. Missing entire waves are supported.

## coverage.csv

| Column | Meaning |
| --- | --- |
| wave | Wave label |
| observed | Unique participants observed |
| baseline_observed | Observed members of the first-wave cohort |
| baseline_fraction | Baseline observed divided by baseline size; blank if baseline is empty |
| first_seen | Participants appearing for the first time |
| returning | Previously observed participants absent from the preceding wave |

## transitions.csv

| Column | Meaning |
| --- | --- |
| from_wave, to_wave | Consecutive waves in declared order |
| retained | Present in both waves |
| absent_next | Present in the earlier wave but absent in the later wave |
| added | Present in the later wave but absent in the earlier wave |
| retention | Retained divided by earlier-wave count; blank if earlier wave is empty |

## patterns.csv

| Column | Meaning |
| --- | --- |
| pattern | String of zeros and ones in declared wave order; preserve leading zeros |
| participants | Number of observed participants with this pattern |

Fractions use the 0–1 scale. Counts are nonnegative integers. Import `pattern` as text when opening the CSV in a spreadsheet.
