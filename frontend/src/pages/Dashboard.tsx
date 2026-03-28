import { useEffect, useState } from "react";
import SummaryCard from "../components/SummaryCard";
import { apiFetch } from "../api/client";

interface CostSummary {
  total_spend_usd: number;
  period: string;
}

interface FleetSummary {
  total_devices: number;
  compliance_rate_pct: number;
}

interface IdentitySummary {
  total_users: number;
  mfa_adoption: { enabled_pct: number };
  stale_accounts: { no_sign_in_90d: number };
}

/**
 * Main dashboard page showing high-level KPIs across all three domains.
 * Each card links conceptually to its detail page.
 */
export default function Dashboard() {
  const [costs, setCosts] = useState<CostSummary | null>(null);
  const [fleet, setFleet] = useState<FleetSummary | null>(null);
  const [identity, setIdentity] = useState<IdentitySummary | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([
      apiFetch<CostSummary>("/api/costs/summary"),
      apiFetch<FleetSummary>("/api/fleet/summary"),
      apiFetch<IdentitySummary>("/api/identity/summary"),
    ])
      .then(([c, f, i]) => {
        setCosts(c);
        setFleet(f);
        setIdentity(i);
      })
      .catch((err) => setError(err.message));
  }, []);

  if (error) {
    return <div style={{ color: "#d63031", padding: 20 }}>Error: {error}</div>;
  }

  const loading = !costs || !fleet || !identity;

  return (
    <div>
      <h1 style={{ fontSize: 24, marginBottom: 24 }}>Operations Overview</h1>

      {loading ? (
        <p style={{ color: "#636e72" }}>Loading...</p>
      ) : (
        <div style={{ display: "flex", gap: 16, flexWrap: "wrap" }}>
          <SummaryCard
            title="Monthly Cloud Spend"
            value={`$${costs.total_spend_usd.toLocaleString()}`}
            subtitle={costs.period}
            accent="#0984e3"
          />
          <SummaryCard
            title="Managed Devices"
            value={fleet.total_devices.toLocaleString()}
            subtitle={`${fleet.compliance_rate_pct}% compliant`}
            accent="#00b894"
          />
          <SummaryCard
            title="Total Users"
            value={identity.total_users.toLocaleString()}
            subtitle={`${identity.mfa_adoption.enabled_pct}% MFA enabled`}
            accent="#6c5ce7"
          />
          <SummaryCard
            title="Stale Accounts (90d)"
            value={identity.stale_accounts.no_sign_in_90d}
            subtitle="No sign-in in 90+ days"
            accent="#fdcb6e"
          />
        </div>
      )}
    </div>
  );
}
