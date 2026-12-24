# Contributing

Thanks for considering a contribution to CorporateBaddie.

## Before you start

- Read the root [README](README.md) and [development guide](docs/DEVELOPMENT.md).
- For substantial changes, open an issue first to discuss the problem and intended approach.
- Do not include credentials, private datasets, customer records, or other confidential information in commits or test fixtures.

## Development setup

~~~bash
npm ci
cp .env.example .env
npm run dev:full
~~~

Use Windows PowerShell's Copy-Item .env.example .env if needed.

## Before opening a pull request

Run the relevant checks:

~~~bash
npm run lint
npm run test:all
npm run build
~~~

For changes to the Agensi skill package, also run:

~~~bash
cd marketplace/agensi/corporate-baddie-decision-analyst
python -m unittest discover -s tests -v
~~~

## Pull request expectations

- Keep changes focused and explain the user-facing impact.
- Add or update tests when behavior changes.
- Update documentation when commands, API behavior, configuration, or limitations change.
- Avoid introducing unsupported claims about model accuracy, causality, forecasting, or external research.
- Never commit generated build output, local data, or secrets.
- Include screenshots for meaningful UI changes when practical.

## Project principles

- Evidence over eloquence.
- Deterministic calculations should remain inspectable.
- Uncertainty and missing evidence must be explicit.
- LLMs provide decision support; they do not make decisions on behalf of users.
