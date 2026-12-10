"""Merge overlapping fictional employment month intervals to measure non-overlapping calendar coverage, with explicit exclusive end dates."""
import argparse
import json
from pathlib import Path
from collections import Counter, defaultdict, deque
from decimal import Decimal
from datetime import datetime, timezone
import re


def require(ok, message):
    if not ok:
        raise ValueError(message)


def obj(value, keys):
    require(isinstance(value, dict) and set(value) == set(keys.split()), 'invalid fields')
    return value


def arr(value, limit=10000):
    require(isinstance(value, list) and len(value) <= limit, 'invalid list')
    return value


def integer(value, low=0, high=10**12):
    require(type(value) is int and low <= value <= high, 'invalid integer')
    return value


def label(value):
    require(isinstance(value, str) and 0 < len(value) <= 128 and bool(value.strip()), 'invalid label')
    return value


def stamp(value):
    require(isinstance(value, str) and len(value) <= 64, 'invalid timestamp')
    d = datetime.fromisoformat(value.replace('Z', '+00:00'))
    require(d.tzinfo is not None and d.utcoffset() is not None, 'timezone required')
    return d.astimezone(timezone.utc)

def analyze(p):
    obj(p,'intervals'); spans=[]; raw=0
    def month(v):
        require(isinstance(v,str) and re.fullmatch(r'[0-9]{4}-(0[1-9]|1[0-2])',v),'invalid month')
        y,m=map(int,v.split('-')); require(y>0,'invalid year'); return y*12+m-1
    for v in arr(p['intervals']):
        obj(v,'start end'); a,b=month(v['start']),month(v['end']); require(a<b,'empty or reversed interval')
        spans.append((a,b)); raw+=b-a
    merged=[]
    for a,b in sorted(spans):
        if merged and a<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],b)
        else: merged.append([a,b])
    coverage=sum(b-a for a,b in merged)
    return {'raw_months':raw,'covered_months':coverage,'overlap_months':raw-coverage,'merged_intervals':len(merged)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        require(args.input.is_file(), 'regular file required')
        with args.input.open('rb') as f:
            data = f.read(2_000_001)
        require(len(data) <= 2_000_000, 'input too large')
        print(json.dumps(analyze(json.loads(data)), indent=2, allow_nan=False))
    except (ValueError, TypeError, OSError, OverflowError, RecursionError):
        parser.exit(2, 'Invalid input\n')


if __name__ == '__main__':
    main()
