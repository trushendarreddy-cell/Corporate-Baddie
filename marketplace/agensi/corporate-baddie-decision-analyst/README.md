# Corporate-Baddie Decision Analyst

A marketplace-focused, local-first edition of Corporate-Baddie. It profiles a business CSV, calculates reproducible descriptive evidence, flags unusual values for review, and guides an agent to produce an evidence-led decision brief.

## Quick start

Requires Python 3.10+ and no third-party packages.

```bash
python scripts/analyze_csv.py examples/sample_sales.csv --question "Compare revenue by region" --group-by region --metric revenue
python -m unittest discover -s tests -v
```

The analyzer writes a JSON report to stdout and exits non-zero on invalid input. Use `--group-by` and `--metric` together for category-level comparisons. It never modifies the input file or makes network requests.

## What it does

- Profiles rows, columns, missing cells, duplicate rows, and numeric coverage.
- Calculates count, mean, median, min, max, sample standard deviation, and quartiles.
- Flags IQR outliers as review signals.
- Optionally aggregates a numeric metric by a categorical column for segment comparisons.
- Emits explicit limitations and a non-probabilistic evidence note.
- Uses only the Python standard library.

## What it does not do

This edition does not parse Excel, connect to a database, forecast, establish causality, execute generated code, or call external research tools. Agensi research tools are called by the buyer's connected agent from the skill instructions; bundled scripts cannot call Agensi tools.

## Agensi packaging

The upload ZIP is built from an explicit allowlist by `../build_package.py`. It contains only:

- `SKILL.md`
- `scripts/analyze_csv.py`
- `examples/sample_sales.csv`

Build and validate it from the repository root:

```bash
python marketplace/agensi/build_package.py --output dist/corporate-baddie-decision-analyst.zip
```

The builder checks required frontmatter, text-only file types, the 20 KB per-script guideline, the 50 MB ZIP limit, the exact file allowlist, and ZIP integrity. GitHub Actions builds the ZIP and publishes it as the `corporate-baddie-agensi-skill` workflow artifact.

Agensi runs each bundled script as shipped from a temporary file. A script cannot read other files from the skill package, so the analyzer is self-contained and accepts the user's CSV path as an argument. The package deliberately excludes tests, repository metadata, and this development README.

Keep the original Corporate-Baddie application and its MIT licence separate. Do not list the full web application as if it were a standalone skill.

## Research and tool costs

The skill asks the buyer before using the named Agensi Exa research tool. It plans one focused query per run by default; additional searches require a revised plan and approval. Tool usage is charged separately to the buyer's Agensi balance and does not increase creator revenue. Prices are not hard-coded because Agensi can change them.

## Data handling

The helper runs locally and performs no network access. Do not pass raw customer-level, employee, financial-account, or otherwise confidential records to third-party research tools. External research uses only minimized, non-sensitive questions and requires buyer approval.

## Before publishing

Test the exact ZIP in a connected Agensi agent, verify that the agent can run the packaged Python script against a user-selected CSV, inspect the live listing preview, and confirm payout eligibility and creator terms in the dashboard.
