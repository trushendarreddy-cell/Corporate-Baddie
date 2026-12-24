# CorporateBaddie

> **Evidence-first business decision intelligence.**
> Turn business datasets into traceable findings, risk signals, and practical decision briefs.

[![CI](https://github.com/trushendarreddy-cell/Corporate-Baddie/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/trushendarreddy-cell/Corporate-Baddie/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Node.js](https://img.shields.io/badge/Node.js-20%2B-339933?logo=node.js&logoColor=white)](https://nodejs.org/)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)

![CorporateBaddie 3D decision core and onboarding](docs/images/intro.jpg)

CorporateBaddie is a full-stack decision-support application for exploring business data and investigating operational questions. It combines deterministic data profiling and metric calculations with optional LLM-assisted reasoning, a guided investigation workspace, and exportable reports.

The central principle is simple: **a fluent answer is not evidence.** The application is designed to make data coverage, assumptions, anomalies, and uncertainty visible instead of presenting unsupported conclusions as facts.

![CorporateBaddie investigation dashboard](docs/images/dashboard.jpg)

## Project status

CorporateBaddie is an actively developed project intended for local evaluation and continued engineering. The repository includes automated CI, application test suites, a production frontend build, and a separate Agensi skill package.

It is **not yet a hardened public production service**. Authentication, authorization, tenant isolation, production-grade secrets management, rate limiting, and deployment-specific operational controls must be implemented and reviewed before exposing the API to untrusted users or the public internet.

## What it does

- **Create workspaces** with business context, objectives, currency, and KPIs.
- **Import tabular data** from CSV, XLSX, and XLS files.
- **Profile datasets** with inferred column types, missing-value statistics, sample rows, and SHA-256 file fingerprints.
- **Explore dataset relationships** by identifying candidate join keys across uploaded datasets.
- **Run investigations** against selected workspace data using deterministic calculations and structured reasoning.
- **Inspect evidence** through findings, anomalies, trends, data-quality indicators, and investigation audit records.
- **Ask follow-up questions** using the evidence attached to an investigation.
- **Export reports** as executive PDF briefs and structured JSON/CSV audit data.
- **Visualize the workflow** through a React interface and interactive Three.js decision core.

### AI provider support

The backend supports a configurable provider fallback sequence:

1. xAI or Groq through the grok provider slot.
2. Google Gemini.
3. Z.ai.

Set LLM_PRIMARY to choose the first provider. The remaining providers are attempted as fallbacks. Provider credentials are optional for local deterministic data workflows, but AI-generated reasoning requires at least one valid provider key.

The optional Python bridge can connect to a separately installed Analytica-AI project. That integration is not bundled as a self-contained multi-agent runtime in this repository. The current bridge performs local Pandas-based analysis and attempts to use the configured external project's LLM integration when available.

**External market research is not guaranteed by the current application.** Do not treat a missing source list as verified market intelligence. The separate Agensi skill documents an approval-based external research workflow for marketplace users.

## How it works

~~~mermaid
flowchart TD
    U[User] --> F[React workspace]
    F --> API[Express REST API]
    API --> ING[CSV / XLSX / XLS ingestion]
    ING --> STORE[Local JSONL store and workspace catalog]
    API --> DET[Deterministic profiling and metrics]
    API --> PY[Optional Python bridge]
    API --> LLM[Configurable LLM provider fallback]
    DET --> RES[Investigation result and audit data]
    PY --> RES
    LLM --> RES
    RES --> UI[Evidence view, follow-up Q&A, PDF and data exports]
~~~

### Main components

| Layer | Implementation | Responsibility |
|---|---|---|
| Frontend | React 19, TypeScript, Vite, Tailwind CSS | Workspace setup, dashboard, investigation UI, reporting |
| 3D experience | Three.js | Interactive decision-core visualization and onboarding |
| API | Node.js, Express, TypeScript | Workspace, dataset, investigation, and Q&A endpoints |
| Data ingestion | Multer, XLSX, custom profiling | CSV/Excel parsing, schema inference, file fingerprints |
| Persistence | JSON metadata and JSONL tables | Local workspace and dataset storage |
| Reasoning | Deterministic TypeScript engines and optional LLM providers | Evidence calculations and assisted synthesis |
| Optional bridge | Python 3.11+, Pandas, external Analytica-AI checkout | Local Python analysis and optional external LLM integration |

## Quick start

### Requirements

- Node.js 20 or newer
- npm 10 or newer
- Python 3.11 or newer only if you intend to configure the optional Python bridge

### 1. Clone and install

~~~bash
git clone https://github.com/trushendarreddy-cell/Corporate-Baddie.git
cd Corporate-Baddie
npm ci
~~~

### 2. Configure the environment

Create a local environment file:

~~~bash
# macOS / Linux
cp .env.example .env

# Windows PowerShell
Copy-Item .env.example .env
~~~

Add credentials only for the providers you intend to use. Never commit .env or real credentials.

| Variable | Purpose | Default |
|---|---|---|
| API_PORT | Express API port | 4000 |
| CORS_ORIGIN | Allowed browser origin(s), comma-separated | http://localhost:3000 |
| DATA_DIR | Local data directory | ./server/data |
| LLM_PRIMARY | First provider: grok, gemini, or zai | grok |
| LLM_TIMEOUT_MS | Provider request timeout | 30000 |
| XAI_API_KEY | xAI credential | Optional |
| GROQ_API_KEY | Groq credential for the grok provider slot | Optional |
| XAI_MODEL | Override model for the xAI/Groq provider slot | Provider-dependent |
| GEMINI_API_KEY | Google Gemini credential | Optional |
| GEMINI_MODEL | Gemini model override | gemini-2.5-flash |
| ZAI_API_KEY | Z.ai credential | Optional |
| ZAI_MODEL | Z.ai model override | glm-5 |
| ZAI_BASE_URL | Z.ai-compatible API base URL | https://api.z.ai/api/paas/v4 |

For the optional Python bridge, configure AGENT_PYTHON with the Python executable, AGENT_HOME with the external project's import path, and ANALYTICA_AI_HOME with its checkout path. The bridge also requires its Python dependencies, including Pandas and python-dotenv, plus a compatible external Analytica-AI installation.

### 3. Start the application

Run the frontend and API together:

~~~bash
npm run dev:full
~~~

Or run them separately:

~~~bash
# Terminal 1
npm run api

# Terminal 2
npm run dev
~~~

Open http://localhost:3000. The API listens on http://localhost:4000.

## API overview

Base URL: http://localhost:4000/api

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | API health, storage status, and configured provider flags |
| GET | /ready | Storage readiness probe |
| GET / POST | /workspaces | List or create workspaces |
| GET / PATCH | /workspaces/:workspaceId | Read or update workspace metadata |
| GET | /workspaces/:workspaceId/datasets | List workspace datasets |
| POST | /workspaces/:workspaceId/datasets/upload | Upload CSV, XLSX, or XLS data |
| GET | /workspaces/:workspaceId/relationships | Detect candidate dataset relationships |
| GET / DELETE | /datasets/:datasetId | Read or delete a dataset |
| POST | /investigations | Run a workspace investigation |
| GET | /investigations?workspaceId=... | List investigation history |
| GET | /investigations/:runId | Read an investigation |
| GET | /investigations/:runId/evidence | Inspect findings, signals, and evidence |
| GET | /investigations/:runId/audit | Inspect audit metadata |
| POST | /ask | Ask a follow-up question about an investigation |

See [docs/API_SPECIFICATION.txt](docs/API_SPECIFICATION.txt) for request and response details.

## Data, evidence, and uncertainty

- Deterministic metrics are calculated from ingested records before LLM-assisted synthesis.
- Missing or insufficient evidence should be surfaced rather than filled with invented values.
- An anomaly is a signal for investigation, not proof of cause.
- Correlation does not establish causation.
- The application's confidence metric is an evidence-sufficiency indicator, not a calibrated probability that a recommendation is correct.
- LLM output is decision support. Users remain responsible for validating assumptions and deciding what actions to take.
- Workspace data is stored locally by default under server/data. Treat uploaded business data as sensitive and use only synthetic or authorized datasets during evaluation.

## Development and quality checks

Run the same checks used by the repository CI workflow:

~~~bash
# TypeScript typecheck
npm run lint

# Application test suites
npm run test:all

# Production frontend build
npm run build

# Preview the production build locally
npm run preview
~~~

The CI workflow also runs the Agensi skill's Python unit tests and builds its upload archive. See [GitHub Actions](https://github.com/trushendarreddy-cell/Corporate-Baddie/actions).

## Repository layout

~~~text
.
├── .github/workflows/       # CI workflow
├── docs/                    # Architecture, API, and development docs
├── marketplace/agensi/      # Separate Agensi skill and package builder
├── scripts/                 # Application test suites
├── server/                  # Express API, ingestion, storage, LLM, Python bridge
├── src/                     # React application, UI, state, and services
├── .env.example             # Safe local configuration template
├── package.json
└── vite.config.ts
~~~

## Agensi marketplace edition

The repository includes a separate [Corporate-Baddie Decision Analyst skill](marketplace/agensi/corporate-baddie-decision-analyst/README.md). It packages a focused CSV analysis workflow for agent marketplaces; it does not install or run the full React/Express application.

Run its tests:

~~~bash
cd marketplace/agensi/corporate-baddie-decision-analyst
python -m unittest discover -s tests -v
~~~

Build the upload archive:

~~~bash
python marketplace/agensi/build_package.py --output dist/corporate-baddie-decision-analyst.zip
~~~

See [marketplace/agensi/listing-copy.md](marketplace/agensi/listing-copy.md) for the draft listing description and submission checklist.

## Security and production deployment

This repository is currently configured for local development and evaluation. Before deploying it for real users:

- Add authentication, authorization, and workspace-level tenant isolation.
- Restrict CORS to trusted origins and put the API behind HTTPS.
- Add request rate limits, upload quotas, and abuse controls.
- Validate file content as well as extensions; scan uploads where appropriate.
- Define retention, deletion, backup, and encryption policies for business datasets.
- Store provider credentials in a managed secrets system.
- Add structured logs, monitoring, alerting, and operational health checks.
- Review dependency advisories and run security scanning in CI.
- Perform a security review of LLM prompts, tool permissions, and data egress.

See [SECURITY.md](SECURITY.md) for vulnerability reporting guidance and [CONTRIBUTING.md](CONTRIBUTING.md) for the development workflow.

## Documentation

- [Development guide](docs/DEVELOPMENT.md)
- [System architecture](docs/SYSTEM_ARCHITECTURE.txt)
- [API specification](docs/API_SPECIFICATION.txt)
- [Project overview](docs/PROJECT_OVERVIEW.txt)
- [Documentation index](docs/README.md)
- [Backend guide](server/README.md)

## License

Distributed under the MIT License. See [LICENSE](LICENSE).

## Maintainer

**T. Rushendar Reddy** · [GitHub](https://github.com/trushendarreddy-cell) · [Email](mailto:trushendarreddy@gmail.com)
