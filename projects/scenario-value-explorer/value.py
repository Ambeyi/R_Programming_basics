"""Compare alternatives across equally weighted paired scenarios."""
import math
from statistics import mean


def compare(rows, weights):
    weights=list(weights)
    if not weights or len(set(weights))!=len(weights) or any(not math.isfinite(w) or w<0 for w in weights):
        raise ValueError('Weights must be distinct finite nonnegative numbers')
    scenarios={}
    for row in rows:
        scenario=str(row['scenario']).strip(); alternative=str(row['alternative']).strip()
        if not scenario or not alternative: raise ValueError('Labels must not be blank')
        cost,benefit=float(row['cost']),float(row['benefit'])
        if not all(math.isfinite(v) for v in (cost,benefit)): raise ValueError('Values must be finite')
        group=scenarios.setdefault(scenario,{})
        if alternative in group: raise ValueError('Duplicate scenario/alternative pair')
        group[alternative]=(cost,benefit)
    if not scenarios: raise ValueError('At least one paired scenario is required')
    alternatives=sorted(next(iter(scenarios.values())))
    if len(alternatives)<2 or any(set(g)!=set(alternatives) for g in scenarios.values()):
        raise ValueError('Every scenario must contain the same two or more alternatives')
    detail,summary=[],[]
    for weight in weights:
        records={a:[] for a in alternatives}
        for scenario,group in sorted(scenarios.items()):
            values={a:weight*b-c for a,(c,b) in group.items()}
            if not all(math.isfinite(v) for v in values.values()): raise ValueError('Net value overflow')
            best=max(values.values()); winners=[a for a,v in values.items() if v==best]
            for a in alternatives:
                row=dict(weight=weight,scenario=scenario,alternative=a,net_value=values[a],
                         win_share=1/len(winners) if a in winners else 0,regret=best-values[a])
                if not math.isfinite(row['regret']): raise ValueError('Regret overflow')
                detail.append(row);records[a].append(row)
        averages={a:mean(r['net_value'] for r in records[a]) for a in alternatives}
        best_mean=max(averages.values())
        for a in alternatives:
            summary.append(dict(weight=weight,alternative=a,scenarios=len(scenarios),
                mean_net_value=averages[a],win_share=mean(r['win_share'] for r in records[a]),
                mean_regret=mean(r['regret'] for r in records[a]),
                best_expected_value=averages[a]==best_mean))
    return detail,summary
