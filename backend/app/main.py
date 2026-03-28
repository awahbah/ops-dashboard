"""Ops Dashboard — FastAPI application entry point.

Aggregates data from cloud billing, identity, and endpoint management
systems behind a single API surface.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.auth import EntraIDAuthMiddleware
from app.routers import cloud_costs, fleet_status, identity

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Internal operations dashboard API",
)

# --- Middleware (order matters: outermost first) ---

# CORS — allow the React dev server and production frontend origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Entra ID JWT validation (skipped in debug mode)
app.add_middleware(EntraIDAuthMiddleware)

# --- Routers ---
app.include_router(cloud_costs.router)
app.include_router(fleet_status.router)
app.include_router(identity.router)


# --- Health check (excluded from auth) ---
@app.get("/health", tags=["ops"])
async def health_check() -> dict[str, str]:
    """Liveness probe — returns 200 if the process is running."""
    return {"status": "healthy"}
