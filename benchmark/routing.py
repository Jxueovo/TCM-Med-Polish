"""Score observed reference reads from an isolated host. No model calls or preloading."""
import argparse
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(row, trace):
    calls = trace['calls']
    if not isinstance(calls, list) or not all(isinstance(b, list) and b and all(isinstance(s, str) for s in b) for b in calls):
        raise ValueError('calls must be an array of non-empty path arrays, or [] for no reads')
    reads = [p for batch in calls for p in batch]
    required = {'references/' + k + '.md' for k in row['required']}
    allowed = required | {'references/' + k + '.md' for k in row['optional']}
    miss = sorted(required - set(reads))
    extra = sorted(set(reads) - allowed)
    duplicate = sorted(p for p, n in Counter(reads).items() if n > 1)
    over = max(0, (len(calls[0]) if calls else 0) - row['max_initial'])
    return dict(id=row['id'], matched=not (miss or extra or duplicate or over),
                missing=miss, extra=extra, repeated=duplicate, over_budget=over,
                initial=len(calls[0]) if calls else 0, total=len(reads),
                manual_check=row['check'])


def score(cases, traces):
    if not isinstance(traces, list) or not traces:
        raise ValueError('expected a nonempty list of observed traces')
    expected = {row['id']: row for row in cases}
    result = []
    seen = set()
    for t in traces:
        key = t['id']
        if type(key) is not int or key in seen or key not in expected:
            raise ValueError('unknown or repeated id')
        result.append(check(expected[key], t))
        seen.add(key)
    return dict(observed=len(seen), untested=sorted(set(expected)-seen),
                matched=sum(x['matched'] for x in result), results=result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('traces', type=Path, help='JSON, one version and one pass per file')
    args = parser.parse_args()
    try:
        result = score(json.loads((HERE/'routing-cases.json').read_text(encoding='utf8')),
                       json.loads(args.traces.read_text(encoding='utf-8-sig')))
    except (KeyError, ValueError, TypeError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == '__main__':
    main()
