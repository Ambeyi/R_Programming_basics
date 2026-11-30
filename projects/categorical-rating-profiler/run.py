"""Profile categorical features against numeric ratings in a CSV."""
import argparse
import csv
from pathlib import Path
from profiler import profile


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    parser.add_argument('--rating',required=True)
    parser.add_argument('--features',nargs='+',required=True)
    parser.add_argument('--output',type=Path,default=Path('results'))
    args=parser.parse_args()
    with args.input.open(encoding='utf-8-sig',newline='') as stream:
        reader=csv.DictReader(stream)
        headers=reader.fieldnames or []
        if len(headers)!=len(set(headers)) or not set([args.rating]+args.features).issubset(headers):
            raise ValueError('Unique headers and all selected columns are required')
        rows=list(reader)
        if any(None in row or any(v is None for v in row.values()) for row in rows):
            raise ValueError('Row width must match header')
    groups,effects=profile(rows,args.rating,args.features)
    args.output.mkdir(parents=True,exist_ok=True)
    fields=['feature','level','n','mean','median','sd','minimum','maximum','difference_from_overall']
    for name,data,columns in [('groups.csv',groups,fields),('effects.csv',effects,list(effects[0]))]:
        with (args.output/name).open('w',encoding='utf-8',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=columns)
            writer.writeheader();writer.writerows(data)
    print(f'Profiled {len(args.features)} features from {len(rows)} rows')

if __name__=='__main__': main()
