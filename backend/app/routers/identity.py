"""Identity & access management endpoints.

Surfaces Entra ID user statistics, MFA adoption metrics, and risky
sign-in events. In production these call Microsoft Graph API; mock data
is returned for immediate dashboard functionality.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/identity", tags=["identity"])


@router.get("/summary")
async def identity_summary() -> dict:
    """User counts, MFA adoption rate, and stale account metrics."""
    return {
        "total_users": 1_832,
        "active_users_30d": 1_654,
        "mfa_adoption": {
            "enabled_pct": 96.2,
            "phishing_resistant_pct": 42.8,  # FIDO2 / Windows Hello
            "sms_only_pct": 12.1,  # should be migrated off SMS
        },
        "stale_accounts": {
            "no_sign_in_90d": 47,
            "no_sign_in_180d": 18,
            "disabled_pending_deletion": 9,
        },
        "license_summary": {
            "m365_e5_assigned": 1_420,
            "m365_e5_active": 1_380,
            "m365_e3_assigned": 412,
            "m365_e3_active": 274,
        },
        "guest_users": 163,
    }


@router.get("/risk-events")
async def risk_events() -> dict:
    """Recent risky sign-in events from Entra ID Identity Protection."""
    return {
        "total_events_7d": 14,
        "events": [
            {
                "id": "risk-001",
                "user": "bwilson@tillster.com",
                "risk_level": "high",
                "risk_detail": "Impossible travel — sign-in from Chicago then London within 20 minutes",
                "ip_address": "185.220.101.42",
                "location": "London, GB",
                "timestamp": "2026-03-26T22:14:00Z",
                "status": "remediated",
                "action_taken": "MFA challenge succeeded, session revoked as precaution",
            },
            {
                "id": "risk-002",
                "user": "lnguyen@tillster.com",
                "risk_level": "medium",
                "risk_detail": "Sign-in from anonymizer IP (known Tor exit node)",
                "ip_address": "198.98.56.78",
                "location": "Unknown",
                "timestamp": "2026-03-26T18:45:00Z",
                "status": "under_review",
                "action_taken": "Conditional Access blocked sign-in",
            },
            {
                "id": "risk-003",
                "user": "dpark@tillster.com",
                "risk_level": "medium",
                "risk_detail": "Password spray attack detected — multiple failed attempts",
                "ip_address": "45.33.32.156",
                "location": "Frankfurt, DE",
                "timestamp": "2026-03-25T03:22:00Z",
                "status": "remediated",
                "action_taken": "Account temporarily locked, password reset enforced",
            },
            {
                "id": "risk-004",
                "user": "svc-deploy@tillster.com",
                "risk_level": "low",
                "risk_detail": "Service principal sign-in from unfamiliar IP range",
                "ip_address": "34.120.44.12",
                "location": "us-central1 (GCP)",
                "timestamp": "2026-03-25T15:10:00Z",
                "status": "dismissed",
                "action_taken": "Verified — new GCP Cloud Run region added to allowlist",
            },
        ],
    }
