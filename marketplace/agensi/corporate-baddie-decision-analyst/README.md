# Corporate-Baddie Decision Analyst

A marketplace-ready, local-first edition of Corporate-Baddie focused on one clear job: profile a business CSV, calculate reproducible descriptive evidence, flag unusual values for review, and guide an agent to produce a decision brief without overstating certainty.

## Quick start

Requires Python 3.10+ and no third-party packages.

```bash
python scripts/analyze_csv.py examples/sample_sales.csv --question "What should we investigate in this sales dataset?"
python -m unittest discover -s tests -v
```

The analyzer writes a JSON report to stdout and exits non-zero on invalid input. It never modifies the input file or makes network requests.

## What it does

- Profiles rows, columns, missing cells, duplicate rows, and numeric coverage.
- Calculates count, mean, median, min, max, sample standard deviation, and quartiles.
- Flags IQR outliers as review signals.
- Emits explicit limitations and a non-probabilistic evidence note.
- Uses only the Python standard library.

## What it does not do

This edition does not yet parse Excel, connect to a database, forecast, establish causality, execute generated code, call external research tools, or use the main application's optional Analytica-AI bridge. The accompanying skill instructions tell a host agent how to use its actually available research tools without exposing private records.

## Agensi packaging

Submit the contents of this directory as the skill package, subject to Agensi's current upload requirements and review. Keep the original Corporate-Baddie application and its MIT licence separate. Do not list the full web application as if it were a standalone skill.

Before publishing, test the exact uploaded package in Agensi's target agent environment, confirm that the runtime can execute the helper script, and verify the current payout, refund, tool-pricing, and creator terms directly in the creator dashboard.

## Data handling

The helper runs locally and performs no network access. Do not pass raw customer-level, employee, financial-account, or otherwise confidential records to third-party research tools. Only use external research with the user's informed authorization and non-sensitive query terms.
