"""Application configuration loaded from environment variables.

Uses pydantic-settings to validate and type environment variables at startup.
Missing required values will cause a clear error on boot rather than a
runtime surprise.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Central configuration — every value can be overridden via env var."""

    # --- App ---
    app_name: str = "Ops Dashboard API"
    debug: bool = False

    # --- CORS ---
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:5173"]

    # --- Entra ID / Azure AD (for JWT validation) ---
    azure_tenant_id: str = ""
    azure_client_id: str = ""
    # The OIDC issuer URL; used to fetch the JWKS for token verification
    azure_authority: str = ""

    # --- Cloud provider credentials (for future live integrations) ---
    gcp_project_id: str = ""
    aws_account_id: str = ""

    # --- Jamf Pro ---
    jamf_url: str = ""
    jamf_api_token: str = ""

    # --- Microsoft Graph (Intune + Entra ID) ---
    graph_tenant_id: str = ""
    graph_client_id: str = ""
    graph_client_secret: str = ""

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


# Singleton — import this instance everywhere
settings = Settings()
