"""Entra ID (Azure AD) JWT token validation middleware.

OIDC Flow Overview
------------------
1. The React frontend redirects the user to Entra ID's /authorize endpoint.
2. The user authenticates (with MFA if required by Conditional Access).
3. Entra ID returns an authorization code to the frontend's redirect URI.
4. The frontend exchanges the code for an access token (via MSAL.js).
5. The frontend sends the access token in the Authorization header on every
   API request: `Authorization: Bearer <token>`.
6. This middleware intercepts each request, extracts the Bearer token, and
   validates it against Entra ID's published JWKS (JSON Web Key Set).

Token Validation Steps
----------------------
- Decode the JWT header to find the `kid` (key ID).
- Fetch the JWKS from https://login.microsoftonline.com/{tenant}/discovery/v2.0/keys
  (cached after first fetch).
- Find the matching public key and verify the signature.
- Validate standard claims: `iss` (issuer), `aud` (audience/client_id),
  `exp` (expiration), `nbf` (not before).
- Optionally check custom claims like `roles` or `groups` for RBAC.

In production, replace the stub below with actual JWKS fetching and
jose-based verification. The stub currently passes all requests through
so the dashboard works out of the box with mock data.
"""

from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Optional

from app.config import settings

# FastAPI security scheme — tells Swagger UI to show a Bearer token input
bearer_scheme = HTTPBearer(auto_error=False)


class EntraIDAuthMiddleware(BaseHTTPMiddleware):
    """Validate Entra ID JWT on protected routes.

    Paths that start with /api/ require a valid token. Health checks and
    docs are excluded so the service remains observable without auth.
    """

    # Routes that skip authentication
    EXEMPT_PREFIXES = ("/health", "/docs", "/redoc", "/openapi.json")

    async def dispatch(self, request: Request, call_next):
        # Skip auth for exempt paths
        if any(request.url.path.startswith(p) for p in self.EXEMPT_PREFIXES):
            return await call_next(request)

        # In debug / local-dev mode, skip token validation entirely so the
        # dashboard works with mock data and no Entra ID configuration.
        if settings.debug or not settings.azure_tenant_id:
            return await call_next(request)

        token: Optional[str] = _extract_bearer_token(request)
        if token is None:
            raise HTTPException(status_code=401, detail="Missing authorization token")

        # --- STUB: Replace with real validation ---
        # In production this would:
        #   1. Fetch JWKS from settings.azure_authority + "/discovery/v2.0/keys"
        #   2. Decode and verify with python-jose:
        #      payload = jwt.decode(
        #          token,
        #          key,
        #          algorithms=["RS256"],
        #          audience=settings.azure_client_id,
        #          issuer=f"https://login.microsoftonline.com/{settings.azure_tenant_id}/v2.0",
        #      )
        #   3. Attach payload to request.state for downstream route handlers
        # -----------------------------------------

        return await call_next(request)


def _extract_bearer_token(request: Request) -> Optional[str]:
    """Pull the Bearer token from the Authorization header."""
    auth_header: Optional[str] = request.headers.get("Authorization")
    if auth_header and auth_header.startswith("Bearer "):
        return auth_header[7:]
    return None
