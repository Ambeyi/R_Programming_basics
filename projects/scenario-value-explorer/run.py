"""Read paired cost/benefit scenarios and export value comparisons."""
import argparse,csv
from pathlib import Path
from value import compare


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    parser.add_argument('--weights',type=float,nargs='+',required=True)
    parser.add_argument('--output',type=Path,default=Path('results'))
    args=parser.parse_args()
    with args.input.open(encoding='utf-8-sig',newline='') as stream:
        reader=csv.DictReader(stream); headers=reader.fieldnames or []
        if len(headers)!=len(set(headers)) or not {'scenario','alternative','cost','benefit'}.issubset(headers):
            raise ValueError('Unique headers and required columns must be present')
        rows=list(reader)
        if any(None in row or any(v is None for v in row.values()) for row in rows):
            raise ValueError('CSV row width mismatch')
    detail,summary=compare(rows,args.weights)
    args.output.mkdir(parents=True,exist_ok=True)
    for filename,data in [('detail.csv',detail),('summary.csv',summary)]:
        with (args.output/filename).open('w',encoding='utf-8',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
    print(f'Wrote {len(detail)} scenario results and {len(summary)} summaries')

if __name__=='__main__':main()
