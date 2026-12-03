# Scenario Value Explorer

Compare alternatives using paired cost-and-benefit scenarios across a range of valuation weights. The workflow reports net values, win shares and expected regret with transparent calculations and reproducible CSV results.

## Features

- Evaluate multiple valuation weights in one run.
- Preserve paired scenarios across all alternatives.
- Calculate scenario-level net value and regret.
- Split win shares equally across exact ties.
- Identify alternatives with the highest mean net value.
- Validate finite values, complete scenario pairs and unique identifiers.
- Include synthetic examples and nine automated tests.

## Run

Python 3.10+ is required; no external packages are needed. From this project directory:

```bash
python run.py examples/scenarios.csv --weights 0 2 5 10 --output results
python -m unittest -v
```

Replace the CSV with your own paired scenarios. Higher benefit values must represent better outcomes. The chosen weights convert benefit units into cost units. Output files of the same names are overwritten.

## Synthetic example

Four fictional scenarios compare Alpha and Beta. At weight **2**, Alpha has mean net value **−2.25**, compared with **−4.75** for Beta. At weight **5**, Beta has higher mean net value (**11.75** versus **9.75**), although each option wins half the scenarios. At weight **10**, Beta wins three of four scenarios and has mean regret **0.75**.

The example produces [32 detailed results](results/detail.csv) and [8 summaries](results/summary.csv). These values demonstrate the software on arbitrary synthetic inputs, not measured outcomes or recommended choices.

## Project files

| File | Purpose |
|---|---|
| value.py | Paired scenario comparison engine |
| run.py | CSV command-line workflow |
| test_value.py | Nine scoring, tie and validation tests |
| examples/scenarios.csv | Fictional paired scenario inputs |
| results/ | Reproducible example reports |
| [METHODS.md](METHODS.md) | Definitions, assumptions and limitations |
| [DATA_DICTIONARY.md](DATA_DICTIONARY.md) | Input and output schemas |
| requirements.txt | Runtime dependency note |

An independent Decimal calculation reconciles the example mean values and regrets. Win share reflects the supplied equally weighted scenarios and is distinct from maximising expected value.
