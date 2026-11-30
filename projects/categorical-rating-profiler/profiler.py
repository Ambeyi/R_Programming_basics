"""Descriptive categorical rating summaries with feature-specific samples."""
import math
from collections import defaultdict
from statistics import mean, median, stdev


def profile(rows, rating, features):
    if not features or len(set(features)) != len(features) or rating in features:
        raise ValueError('Provide distinct feature columns excluding the rating')
    clean=[]
    for row in rows:
        if any(k not in row for k in [rating]+features):
            raise ValueError('Missing required column')
        raw=row[rating]
        if raw is None or str(raw).strip()=='':
            value=None
        else:
            value=float(raw)
            if not math.isfinite(value): raise ValueError('Rating must be finite')
        clean.append((row,value))
    groups, effects=[],[]
    for feature in features:
        buckets=defaultdict(list)
        missing_rating=missing_feature=0
        for row,value in clean:
            label=row[feature]
            blank=label is None or str(label).strip()==''
            missing_rating+=value is None
            missing_feature+=blank
            if value is not None and not blank:
                buckets[str(label)].append(value)
        values=[v for bucket in buckets.values() for v in bucket]
        n=len(values)
        overall=mean(values) if n else None
        total=sum((v-overall)**2 for v in values) if n else 0
        between=sum(len(v)*(mean(v)-overall)**2 for v in buckets.values()) if n else 0
        for label, bucket in sorted(buckets.items()):
            groups.append(dict(feature=feature,level=label,n=len(bucket),mean=mean(bucket),
                median=median(bucket),sd=stdev(bucket) if len(bucket)>1 else None,
                minimum=min(bucket),maximum=max(bucket),difference_from_overall=mean(bucket)-overall))
        effects.append(dict(feature=feature,input_rows=len(rows),usable_rows=n,
            excluded_rows=len(rows)-n,missing_rating_rows=missing_rating,
            missing_feature_rows=missing_feature,levels=len(buckets),
            overall_mean=overall,eta_squared=between/total if total else None))
    return groups,effects
