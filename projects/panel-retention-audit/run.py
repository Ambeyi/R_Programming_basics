"""Export aggregate panel participation summaries from a CSV."""
import argparse
import csv
from pathlib import Path
from audit import audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--waves', nargs='+', required=True)
    parser.add_argument('--output', type=Path, default=Path('results'))
    args = parser.parse_args()
    with args.input.open(encoding='utf-8', newline='') as stream:
        results = audit(list(csv.DictReader(stream)), args.waves)
    args.output.mkdir(parents=True, exist_ok=True)
    for filename, rows in zip(['coverage.csv', 'transitions.csv', 'patterns.csv'], results):
        with (args.output/filename).open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    print('Exported coverage, transitions and participation patterns')


if __name__ == '__main__':
    main()
