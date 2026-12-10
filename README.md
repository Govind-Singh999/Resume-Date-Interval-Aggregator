# Resume Date Interval Aggregator

**GOVIND AI LABS — Govind Singh Kushwah**

Merge overlapping fictional employment month intervals to measure non-overlapping calendar coverage, with explicit exclusive end dates.

## Quick Start

Python 3.10+; standard library only. No external APIs.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Example and Verification

Input: `examples/input.json`. Expected output: `examples/output.json`. Invalid inputs exit 2. 9 local tests passed, including positive and malformed-input CLI checks. See `TEST_REPORT.txt`. GitHub Actions is configured but has not run remotely.

## Scope and Limitations

Offline educational utility for fictional data. Synthetic calendar arithmetic only; not a candidate score, verified employment history, or hiring recommendation.

## Research Context and Attribution

- [OmkarPathak/pyresparser](https://github.com/OmkarPathak/pyresparser) — previously reported root license metadata: GPL-3.0; research reference only.
- [OmkarPathak/ResumeParser](https://github.com/OmkarPathak/ResumeParser) — previously reported root license metadata: MIT; research reference only.

Independently written with AI assistance; no upstream source code, data, models or assets copied or bundled. Upstream licenses remain with their respective owners. Original contribution: MIT, as authorized by the repository owner.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
