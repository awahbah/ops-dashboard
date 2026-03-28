import { useEffect, useState } from "react";
import SummaryCard from "../components/SummaryCard";
import { apiFetch } from "../api/client";

interface ServiceCost {
  service: string;
  spend_usd: number;
  change_pct: number;
}

interface CostData {
  period: string;
  total_spend_usd: number;
  by_provider: { gcp: number; aws: number };
  by_service: ServiceCost[];
}

interface Recommendation {
  id: string;
  category: string;
  title: string;
  description: string;
  estimated_savings_usd: number;
  effort: string;
  provider: string;
}

interface RecommendationData {
  total_estimated_savings_usd: number;
  recommendations: Recommendation[];
}

/**
 * Detailed cloud cost view with per-service breakdown and optimization
 * recommendations. Trend chart is a placeholder for a charting library
 * (Recharts, Chart.js, etc.).
 */
export default function CloudCosts() {
  const [costs, setCosts] = useState<CostData | null>(null);
  const [recs, setRecs] = useState<RecommendationData | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([
      apiFetch<CostData>("/api/costs/summary"),
      apiFetch<RecommendationData>("/api/costs/recommendations"),
    ])
      .then(([c, r]) => {
        setCosts(c);
        setRecs(r);
      })
      .catch((err) => setError(err.message));
  }, []);

  if (error) {
    return <div style={{ color: "#d63031", padding: 20 }}>Error: {error}</div>;
  }
  if (!costs || !recs) {
    return <p style={{ color: "#636e72" }}>Loading...</p>;
  }

  return (
    <div>
      <h1 style={{ fontSize: 24, marginBottom: 24 }}>Cloud Costs</h1>

      {/* Summary cards */}
      <div
        style={{ display: "flex", gap: 16, flexWrap: "wrap", marginBottom: 32 }}
      >
        <SummaryCard
          title="Total Spend"
          value={`$${costs.total_spend_usd.toLocaleString()}`}
          subtitle={costs.period}
        />
        <SummaryCard
          title="GCP"
          value={`$${costs.by_provider.gcp.toLocaleString()}`}
          accent="#4285f4"
        />
        <SummaryCard
          title="AWS"
          value={`$${costs.by_provider.aws.toLocaleString()}`}
          accent="#ff9900"
        />
        <SummaryCard
          title="Potential Savings"
          value={`$${recs.total_estimated_savings_usd.toLocaleString()}`}
          accent="#00b894"
        />
      </div>

      {/* Trend chart placeholder */}
      <div
        style={{
          background: "#fff",
          borderRadius: 8,
          padding: 24,
          marginBottom: 32,
          boxShadow: "0 1px 3px rgba(0,0,0,0.08)",
          minHeight: 200,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          color: "#b2bec3",
        }}
      >
        {/* Replace with Recharts / Chart.js trend visualization */}
        6-Month Trend Chart — integrate a charting library here
      </div>

      {/* Service breakdown table */}
      <h2 style={{ fontSize: 18, marginBottom: 12 }}>Spend by Service</h2>
      <table
        style={{
          width: "100%",
          borderCollapse: "collapse",
          background: "#fff",
          borderRadius: 8,
          overflow: "hidden",
          boxShadow: "0 1px 3px rgba(0,0,0,0.08)",
        }}
      >
        <thead>
          <tr style={{ background: "#f5f6fa", textAlign: "left" }}>
            <th style={{ padding: "10px 16px" }}>Service</th>
            <th style={{ padding: "10px 16px" }}>Spend</th>
            <th style={{ padding: "10px 16px" }}>MoM Change</th>
          </tr>
        </thead>
        <tbody>
          {costs.by_service.map((s) => (
            <tr key={s.service} style={{ borderTop: "1px solid #f0f0f0" }}>
              <td style={{ padding: "10px 16px" }}>{s.service}</td>
              <td style={{ padding: "10px 16px" }}>
                ${s.spend_usd.toLocaleString()}
              </td>
              <td
                style={{
                  padding: "10px 16px",
                  color: s.change_pct < 0 ? "#00b894" : "#d63031",
                }}
              >
                {s.change_pct > 0 ? "+" : ""}
                {s.change_pct}%
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      {/* Recommendations */}
      <h2 style={{ fontSize: 18, margin: "32px 0 12px" }}>
        Optimization Recommendations
      </h2>
      <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
        {recs.recommendations.map((r) => (
          <div
            key={r.id}
            style={{
              background: "#fff",
              borderRadius: 8,
              padding: 16,
              boxShadow: "0 1px 3px rgba(0,0,0,0.08)",
              borderLeft: `3px solid ${r.provider === "gcp" ? "#4285f4" : "#ff9900"}`,
            }}
          >
            <div
              style={{
                display: "flex",
                justifyContent: "space-between",
                marginBottom: 4,
              }}
            >
              <strong>{r.title}</strong>
              <span style={{ color: "#00b894", fontWeight: 600 }}>
                -${r.estimated_savings_usd.toLocaleString()}/mo
              </span>
            </div>
            <p style={{ fontSize: 14, color: "#636e72", margin: 0 }}>
              {r.description}
            </p>
            <div style={{ fontSize: 12, color: "#b2bec3", marginTop: 8 }}>
              {r.category} | {r.effort} effort | {r.provider.toUpperCase()}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
