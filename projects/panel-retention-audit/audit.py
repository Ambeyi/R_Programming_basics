"""Describe observed participation across explicitly ordered survey waves."""
from collections import Counter


def audit(rows, waves):
    waves = list(waves)
    if len(waves) < 2 or len(set(waves)) != len(waves) or any(not isinstance(w, str) or not w.strip() for w in waves):
        raise ValueError('Supply at least two unique nonblank wave names')
    observed = {w: set() for w in waves}
    seen = set()
    for row in rows:
        person, wave = row['participant_id'].strip(), row['wave'].strip()
        if not person or wave not in observed or (person, wave) in seen:
            raise ValueError('Invalid identifier, unknown wave or duplicate participant-wave')
        seen.add((person, wave))
        observed[wave].add(person)
    if not seen:
        raise ValueError('No observations')
    baseline = observed[waves[0]]
    coverage, transitions = [], []
    encountered = set()
    for i, wave in enumerate(waves):
        current = observed[wave]
        previous = observed[waves[i - 1]] if i else set()
        coverage.append(dict(wave=wave, observed=len(current), baseline_observed=len(current & baseline),
                             baseline_fraction=len(current & baseline)/len(baseline) if baseline else None,
                             first_seen=len(current - encountered),
                             returning=len((current & encountered) - previous)))
        if i:
            transitions.append(dict(from_wave=waves[i-1], to_wave=wave,
                                    retained=len(previous & current), absent_next=len(previous-current),
                                    added=len(current-previous),
                                    retention=len(previous & current)/len(previous) if previous else None))
        encountered |= current
    counts = Counter(''.join('1' if person in observed[w] else '0' for w in waves) for person in encountered)
    patterns = [dict(pattern=p, participants=n) for p, n in sorted(counts.items())]
    return coverage, transitions, patterns
