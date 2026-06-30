[![CI](https://github.com/awahbah/ops-dashboard/actions/workflows/ci.yml/badge.svg)](https://github.com/awahbah/ops-dashboard/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://python.org)
[![React](https://img.shields.io/badge/React-18-61dafb.svg)](https://react.dev)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

# Ops Dashboard

A FastAPI + React template for an IT operations dashboard that aggregates data from cloud billing, identity management, and endpoint management systems into a single view. Designed for IT and platform engineering teams who manage multiple tooling surfaces and want a unified API layer in front of them.

## What runs immediately vs. what needs wiring

**Runs immediately (no credentials needed):**

- `docker compose up --build` starts both services and serves the full UI on port 3000
- All 8 API endpoints respond with structured mock data
- The FastAPI `/docs` (Swagger UI) and `/redoc` pages are live and reflect the real schema

**Requires implementation before production use:**

- Each router contains commented stubs showing exactly where to add live API calls (GCP Billing API, AWS Cost Explorer, Jamf Pro API, Microsoft Graph). The mock data stays in place until you replace those stubs.
- The Entra ID JWT middleware validates the presence of a Bearer token but does not yet verify the signature (stub in `auth.py` documents the JWKS fetch + `python-jose` decode steps). Authentication is bypassed when `AZURE_TENANT_ID` is unset, which is the default for local development.

## Architecture

```mermaid
graph LR
    subgraph fe["Frontend · React 18 + TypeScript · Vite / nginx"]
        pages["Dashboard · Cloud Costs · Fleet Status"]
        client["api/client.ts — fetch wrapper with Bearer token header"]
    end

    subgraph be["Backend · FastAPI · Python 3.12"]
        mw["EntraID JWT Middleware"]
        costs["/api/costs — cloud billing router"]
        fleet["/api/fleet — endpoint management router"]
        id["/api/identity — identity / IAM router"]
        health["/health — liveness probe"]
    end

    fe -->|"HTTP + Bearer token"| mw
    mw --> costs & fleet & id & health
```

The three routers map to three distinct operational domains. Each is a separate FastAPI `APIRouter` with its own prefix and tag, making it straightforward to add authentication middleware or rate limiting per domain without touching the others.

## Quick Start

```bash
git clone https://github.com/awahbah/ops-dashboard && cd ops-dashboard
cp .env.example .env
docker compose up --build
```

- Frontend: [http://localhost:3000](http://localhost:3000)
- Backend API docs: [http://localhost:8000/docs](http://localhost:8000/docs)

### Local development (without Docker)

**Backend:**

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Frontend:**

```bash
cd frontend
npm install
npm run dev   # http://localhost:5173
```

## API Reference

| Endpoint                         | Description                                      |
| -------------------------------- | ------------------------------------------------ |
| `GET /health`                    | Liveness probe                                   |
| `GET /api/costs/summary`         | Monthly spend by service and provider            |
| `GET /api/costs/trends`          | Six-month spend trend                            |
| `GET /api/costs/recommendations` | Cost optimization recommendations                |
| `GET /api/fleet/summary`         | Device counts by OS and compliance rate          |
| `GET /api/fleet/noncompliant`    | Non-compliant device list with issue details     |
| `GET /api/identity/summary`      | User counts, MFA adoption, stale account metrics |
| `GET /api/identity/risk-events`  | Recent risky sign-in events                      |

## Running Tests

```bash
cd backend
pip install -r requirements-dev.txt
python3 -m pytest tests/ -v
```

17 tests cover the full API surface: response shape, field presence, numeric invariants (e.g., provider spend sums to total, device OS breakdown sums to fleet total, risk event count matches the events array length). CI runs these on every push alongside a TypeScript build check.

## Project Structure

```
ops-dashboard/
  backend/
    app/
      main.py              # FastAPI app — CORS + auth middleware + routers
      config.py            # Pydantic-settings — all config from env vars
      auth.py              # EntraID JWT middleware (stub, documents prod impl)
      routers/
        cloud_costs.py     # /api/costs — billing endpoints
        fleet_status.py    # /api/fleet — device management endpoints
        identity.py        # /api/identity — IAM/access endpoints
    tests/
      test_routers.py      # 17 pytest tests
    requirements.txt
    requirements-dev.txt
    Dockerfile             # Multi-stage build, non-root user
  frontend/
    src/
      App.tsx              # Client-side routing
      api/client.ts        # Typed fetch wrapper with auth header injection
      pages/
        Dashboard.tsx      # Overview KPIs — parallel fetches to all three domains
        CloudCosts.tsx     # Cost breakdown table + recommendation list
        FleetStatus.tsx    # OS breakdown table + non-compliant device list
      components/
        Layout.tsx         # Sidebar nav shell
        SummaryCard.tsx    # Reusable metric card (typed props)
    Dockerfile             # Node build → nginx:alpine with SPA routing config
  docker-compose.yml       # Backend health check gates frontend startup
  .env.example
```

## Design Notes

**Config via pydantic-settings.** `config.py` declares all environment variables with types and defaults. A missing required value raises a clear error at startup rather than silently failing at the first request that needs it.

**Auth middleware is path-aware.** `/health`, `/docs`, `/redoc`, and `/openapi.json` are exempt from authentication so the service remains observable and self-documenting without credentials. All `/api/*` routes require a token (or bypass in debug mode).

**Docker: backend health check gates frontend.** The `docker-compose.yml` sets `depends_on: backend: condition: service_healthy`, so the frontend container does not start until the backend passes its `/health` probe. Avoids the race condition where the React app loads before the API is ready.

**TypeScript interfaces per page.** Each React page defines its own `interface` types matching the API response shape. This makes the API contract explicit and catches shape mismatches at build time rather than at runtime.

**Multi-stage Docker builds.** The backend Dockerfile builds into a minimal `python:3.12-slim` image with a non-root `appuser`. The frontend builds in `node:20-alpine` and serves from `nginx:1.27-alpine` with a custom SPA routing config that handles client-side navigation and proxies `/api/` to the backend.

## License

[MIT](LICENSE)
