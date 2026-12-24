# Development Guide

This guide describes the local development workflow and the current architecture of CorporateBaddie.

## Prerequisites

- Node.js 20+
- npm 10+
- Git
- Python 3.11+ only when using the optional Python bridge

## Setup

~~~bash
npm ci
cp .env.example .env
npm run dev:full
~~~

On Windows PowerShell, use Copy-Item .env.example .env instead of cp.

The frontend runs on http://localhost:3000; the Express API runs on http://localhost:4000.

## Architecture at a glance

1. **Frontend:** React and TypeScript provide workspace setup, dataset views, the investigation workbench, grounded follow-up Q&A, and PDF reporting.
2. **API:** Express routes workspace, dataset, investigation, evidence, audit, and follow-up requests.
3. **Ingestion:** CSV, XLSX, and XLS files are parsed, profiled, fingerprinted, and stored as local JSONL records with workspace metadata.
4. **Deterministic analysis:** TypeScript services calculate dataset metrics, data-quality indicators, anomaly signals, and investigation evidence.
5. **LLM assistance:** The provider layer supports xAI/Groq, Gemini, and Z.ai with a configurable first provider and fallback sequence.
6. **Optional Python bridge:** server/agent_bridge.py can be enabled with AGENT_PYTHON and an external Analytica-AI installation. It uses Pandas for local dataset analysis. The external project is not vendored in this repository.

The current backend does not guarantee live external market research. Treat absent external sources as unavailable, not as evidence.

## Evidence and confidence semantics

The confidence metric is an evidence-sufficiency indicator. It is not a calibrated statistical probability or a guarantee that a recommendation is correct. Missing, conflicting, or low-coverage data should remain visible. Anomaly flags are investigation signals, not causal explanations.

## Commands

~~~bash
# Run API and frontend together
npm run dev:full

# Run separately
npm run api
npm run dev

# TypeScript typecheck
npm run lint

# All application test suites
npm run test:all

# Build the frontend for production
npm run build

# Preview the built frontend
npm run preview
~~~

## Test coverage

The application test suites cover execution orchestration, evidence scoring, failure guardrails, storage behavior, ingestion, and LLM response parsing. The Agensi skill has its own Python unit tests and package validation in CI.

## Production readiness

The current application is intended for local development and evaluation. It does not yet provide authentication, authorization, tenant isolation, rate limiting, managed secrets, or a production data-retention policy. Do not expose the API to untrusted networks until those controls and a security review are complete.

See the root [README](../README.md), [API specification](API_SPECIFICATION.txt), and [backend guide](../server/README.md) for additional details.
