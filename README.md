[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://python.org)
[![React](https://img.shields.io/badge/React-18-61dafb.svg)](https://react.dev)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ed.svg)](https://docs.docker.com/compose/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

# Ops Dashboard

Internal operations dashboard that aggregates data from cloud billing, identity (Entra ID), and endpoint management (Jamf/Intune) systems into a single pane of glass. Built for IT and platform engineering teams who need real-time visibility without switching between a dozen consoles.

## Screenshots

> _Screenshots go here once the UI is finalized._

## Architecture

```mermaid
graph LR
    subgraph Frontend
        A[React 18 + TypeScript] -->|Vite dev / nginx prod| B[Reverse Proxy]
    end

    subgraph Backend
        B -->|/api/*| C[FastAPI]
        C --> D[Cloud Costs Router]
        C --> E[Fleet Status Router]
        C --> F[Identity Router]
    end

    subgraph Data Sources
        D -->|httpx| G[GCP Billing API]
        D -->|httpx| H[AWS Cost Explorer]
        E -->|httpx| I[Jamf Pro API]
        E -->|httpx| J[Intune Graph API]
        F -->|httpx| K[Entra ID Graph API]
    end

    subgraph Auth
        C --> L[Entra ID JWT Validation]
    end
```

## Features

- **Cloud Cost Summary** -- Monthly spend by service, 6-month trends, optimization recommendations
- **Fleet Status** -- Device counts by OS, compliance rates, non-compliant device drill-down
- **Identity Overview** -- User counts, MFA adoption, stale account detection, risky sign-in events
- **Entra ID SSO** -- Authentication via corporate identity provider (OIDC/JWT)
- **Dockerized** -- Single `docker compose up` to run the full stack

## Quick Start

```bash
# Clone and configure
git clone <repo-url> && cd ops-dashboard
cp .env.example .env
# Edit .env with your credentials

# Run
docker compose up --build

# Frontend: http://localhost:3000
# Backend API: http://localhost:8000/docs
```

### Local Development (without Docker)

**Backend:**

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Frontend:**

```bash
cd frontend
npm install
npm run dev
```

## API Documentation

Once the backend is running, interactive API docs are available at:

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

### Key Endpoints

| Endpoint                         | Description                               |
| -------------------------------- | ----------------------------------------- |
| `GET /api/costs/summary`         | Monthly cloud spend by service            |
| `GET /api/costs/trends`          | 6-month spend trend data                  |
| `GET /api/costs/recommendations` | Cost optimization recommendations         |
| `GET /api/fleet/summary`         | Device counts and compliance rate         |
| `GET /api/fleet/noncompliant`    | Non-compliant device list                 |
| `GET /api/identity/summary`      | User counts, MFA adoption, stale accounts |
| `GET /api/identity/risk-events`  | Recent risky sign-in events               |
| `GET /health`                    | Backend health check                      |

## Project Structure

```
ops-dashboard/
  backend/
    app/
      main.py              # FastAPI application entry point
      config.py            # Pydantic settings (env vars)
      auth.py              # Entra ID JWT validation middleware
      routers/
        cloud_costs.py     # Cloud billing endpoints
        fleet_status.py    # Endpoint management endpoints
        identity.py        # Identity/access management endpoints
    requirements.txt
    Dockerfile
  frontend/
    src/
      App.tsx              # React app with routing
      api/client.ts        # API client with auth header injection
      pages/
        Dashboard.tsx      # Summary dashboard
        CloudCosts.tsx     # Cost detail view
        FleetStatus.tsx    # Fleet compliance view
      components/
        Layout.tsx         # Sidebar navigation layout
        SummaryCard.tsx    # Reusable metric card
    package.json
    tsconfig.json
    Dockerfile
    index.html
  docker-compose.yml
  .env.example
```

## License

[MIT](LICENSE)
