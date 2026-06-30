"""Backend router tests.

Uses FastAPI's TestClient (backed by httpx) to verify the API surface
without a running server. Auth middleware is bypassed automatically when
AZURE_TENANT_ID is not set (the default), which is correct for CI.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


# ---------------------------------------------------------------------------
# Health
# ---------------------------------------------------------------------------


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "healthy"}


# ---------------------------------------------------------------------------
# Cloud costs
# ---------------------------------------------------------------------------


def test_cost_summary_shape():
    r = client.get("/api/costs/summary")
    assert r.status_code == 200
    data = r.json()
    assert "total_spend_usd" in data
    assert "by_provider" in data
    assert "by_service" in data
    assert isinstance(data["by_service"], list)
    assert len(data["by_service"]) > 0


def test_cost_summary_providers():
    data = client.get("/api/costs/summary").json()
    assert data["by_provider"]["gcp"] > 0
    assert data["by_provider"]["aws"] > 0
    # Total should equal the sum of provider spend
    expected_total = data["by_provider"]["gcp"] + data["by_provider"]["aws"]
    assert data["total_spend_usd"] == expected_total


def test_cost_summary_service_rows_have_required_fields():
    data = client.get("/api/costs/summary").json()
    for row in data["by_service"]:
        assert "service" in row
        assert "spend_usd" in row
        assert "change_pct" in row


def test_cost_trends_six_months():
    r = client.get("/api/costs/trends")
    assert r.status_code == 200
    data = r.json()
    assert "months" in data
    assert len(data["months"]) == 6
    for month in data["months"]:
        assert "month" in month
        assert "gcp" in month
        assert "aws" in month
        assert "total" in month
        assert month["total"] == month["gcp"] + month["aws"]


def test_cost_recommendations_shape():
    r = client.get("/api/costs/recommendations")
    assert r.status_code == 200
    data = r.json()
    assert "total_estimated_savings_usd" in data
    assert "recommendations" in data
    assert len(data["recommendations"]) > 0


def test_cost_recommendations_fields():
    data = client.get("/api/costs/recommendations").json()
    for rec in data["recommendations"]:
        assert "id" in rec
        assert "title" in rec
        assert "estimated_savings_usd" in rec
        assert rec["effort"] in ("low", "medium", "high")
        assert rec["provider"] in ("gcp", "aws")


def test_cost_recommendations_total_matches_sum():
    data = client.get("/api/costs/recommendations").json()
    computed = sum(r["estimated_savings_usd"] for r in data["recommendations"])
    assert data["total_estimated_savings_usd"] == computed


# ---------------------------------------------------------------------------
# Fleet status
# ---------------------------------------------------------------------------


def test_fleet_summary_shape():
    r = client.get("/api/fleet/summary")
    assert r.status_code == 200
    data = r.json()
    assert "total_devices" in data
    assert "compliance_rate_pct" in data
    assert "by_os" in data
    assert isinstance(data["by_os"], list)


def test_fleet_summary_device_count_matches_os_breakdown():
    data = client.get("/api/fleet/summary").json()
    total_from_os = sum(row["count"] for row in data["by_os"])
    assert data["total_devices"] == total_from_os


def test_fleet_noncompliant_shape():
    r = client.get("/api/fleet/noncompliant")
    assert r.status_code == 200
    data = r.json()
    assert "total_noncompliant" in data
    assert "devices" in data


def test_fleet_noncompliant_devices_have_issues():
    data = client.get("/api/fleet/noncompliant").json()
    for device in data["devices"]:
        assert "device_name" in device
        assert "issues" in device
        assert len(device["issues"]) > 0, (
            f"{device['device_name']} has no issues listed"
        )


# ---------------------------------------------------------------------------
# Identity
# ---------------------------------------------------------------------------


def test_identity_summary_shape():
    r = client.get("/api/identity/summary")
    assert r.status_code == 200
    data = r.json()
    assert "total_users" in data
    assert "mfa_adoption" in data
    assert "stale_accounts" in data


def test_identity_mfa_rates_are_percentages():
    data = client.get("/api/identity/summary").json()
    mfa = data["mfa_adoption"]
    for key in ("enabled_pct", "phishing_resistant_pct", "sms_only_pct"):
        assert 0 <= mfa[key] <= 100, f"{key} is out of range: {mfa[key]}"


def test_identity_risk_events_shape():
    r = client.get("/api/identity/risk-events")
    assert r.status_code == 200
    data = r.json()
    assert "total_events_7d" in data
    assert "events" in data


def test_identity_risk_events_valid_levels():
    data = client.get("/api/identity/risk-events").json()
    valid_levels = {"low", "medium", "high"}
    for event in data["events"]:
        assert event["risk_level"] in valid_levels, (
            f"Unexpected risk level: {event['risk_level']}"
        )


def test_identity_risk_event_count_matches():
    data = client.get("/api/identity/risk-events").json()
    assert data["total_events_7d"] == len(data["events"])
