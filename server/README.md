# CorporateBaddie API

The Express service provides the local API, workspace and dataset persistence, deterministic analysis orchestration, and optional LLM-assisted synthesis for the CorporateBaddie frontend.

## Responsibilities

- Workspace creation, retrieval, and updates.
- CSV, XLSX, and XLS upload handling and dataset profiling.
- Local JSONL record storage and workspace metadata persistence.
- Candidate relationship detection across workspace datasets.
- Investigation execution, evidence retrieval, and audit metadata.
- Evidence-constrained follow-up Q&A.
- Configurable LLM provider fallback across xAI/Groq, Gemini, and Z.ai.
- Optional Python bridge to a separately installed Analytica-AI project.

## Architecture

~~~text
React frontend (Vite :3000)
        |
        | HTTP / JSON
        v
Express API (:4000)
        |
        +-- Workspace and investigation store
        |     +-- server/data/corporatebaddie.json
        |     +-- server/data/tables/*.jsonl
        |
        +-- Dataset ingestion and profiling
        |     +-- CSV / XLSX / XLS parsing
        |     +-- schema inference and SHA-256 fingerprinting
        |
        +-- Deterministic analysis and evidence assembly
        |
        +-- Configurable LLM provider fallback
        |     +-- xAI or Groq
        |     +-- Google Gemini
        |     +-- Z.ai
        |
        +-- Optional Python bridge
              +-- local Pandas analysis
              +-- separately installed Analytica-AI integration
~~~

The Python bridge is optional and is not a self-contained agent framework in this repository. External market research is not guaranteed by the current backend.

## Run locally

From the repository root:

~~~bash
npm ci
cp .env.example .env
npm run api
~~~

In another terminal, start the frontend with npm run dev. Or use npm run dev:full to launch both processes.

- Frontend: http://localhost:3000
- API: http://localhost:4000
- Health: GET /api/health
- Readiness: GET /api/ready

## Configuration

See the root [.env.example](../.env.example) for all supported variables and comments. At least one valid provider key is needed for LLM-assisted reasoning. Deterministic local analysis does not require an LLM key.

For the optional Python bridge, set:

- AGENT_PYTHON: path to a Python executable with the bridge dependencies installed.
- AGENT_HOME: external project's import path, if required.
- ANALYTICA_AI_HOME: path to a separately installed Analytica-AI checkout.

Do not commit local paths, environment files, provider keys, or uploaded business data.

## API endpoints

Base path: /api

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Service health, storage availability, and provider configuration flags |
| GET | /ready | Storage readiness |
| GET / POST | /workspaces | List or create workspaces |
| GET / PATCH | /workspaces/:workspaceId | Read or update workspace metadata |
| GET | /workspaces/:workspaceId/datasets | List datasets |
| POST | /workspaces/:workspaceId/datasets/upload | Upload CSV, XLSX, or XLS |
| GET | /workspaces/:workspaceId/relationships | Detect candidate dataset relationships |
| GET / DELETE | /datasets/:datasetId | Read or delete a dataset |
| POST | /investigations | Run an investigation |
| GET | /investigations?workspaceId=... | List investigation history |
| GET | /investigations/:runId | Read an investigation |
| GET | /investigations/:runId/evidence | Read findings, anomalies, trends, sources, and evidence metadata |
| GET | /investigations/:runId/audit | Read audit metadata |
| POST | /ask | Ask a follow-up question about an investigation |

See [API_SPECIFICATION.txt](../docs/API_SPECIFICATION.txt) for request and response examples.

## Upload and storage behavior

- Uploads are limited to one file per request and a maximum size of 100 MB.
- The upload filter accepts CSV, XLSX, and XLS filename extensions.
- Parsed records and metadata are stored locally under DATA_DIR.
- The default storage location is server/data.
- Configure a persistent, access-controlled data directory before using real business data.

## Security and deployment

The current API is intended for local development and evaluation. It does not implement application authentication or authorization, and it should not be exposed to untrusted networks as-is. Before production deployment, add identity and access controls, tenant isolation, rate limiting, secure upload validation, managed secrets, HTTPS, retention controls, monitoring, and a security review.
