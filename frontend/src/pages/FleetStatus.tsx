import { useEffect, useState } from "react";
import SummaryCard from "../components/SummaryCard";
import { apiFetch } from "../api/client";

interface OsBreakdown {
  os: string;
  count: number;
  managed_by: string;
  compliant: number;
  noncompliant: number;
}

interface FleetData {
  total_devices: number;
  compliance_rate_pct: number;
  by_os: OsBreakdown[];
}

interface NoncompliantDevice {
  device_name: string;
  os: string;
  user: string;
  managed_by: string;
  issues: string[];
  last_check_in: string;
}

interface NoncompliantData {
  total_noncompliant: number;
  devices: NoncompliantDevice[];
}

/**
 * Fleet compliance view showing device inventory by OS and a detailed
 * list of non-compliant devices with their specific issues.
 */
export default function FleetStatus() {
  const [fleet, setFleet] = useState<FleetData | null>(null);
  const [noncompliant, setNoncompliant] = useState<NoncompliantData | null>(
    null,
  );
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([
      apiFetch<FleetData>("/api/fleet/summary"),
      apiFetch<NoncompliantData>("/api/fleet/noncompliant"),
    ])
      .then(([f, n]) => {
        setFleet(f);
        setNoncompliant(n);
      })
      .catch((err) => setError(err.message));
  }, []);

  if (error) {
    return <div style={{ color: "#d63031", padding: 20 }}>Error: {error}</div>;
  }
  if (!fleet || !noncompliant) {
    return <p style={{ color: "#636e72" }}>Loading...</p>;
  }

  return (
    <div>
      <h1 style={{ fontSize: 24, marginBottom: 24 }}>Fleet Status</h1>

      {/* Summary cards */}
      <div
        style={{ display: "flex", gap: 16, flexWrap: "wrap", marginBottom: 32 }}
      >
        <SummaryCard
          title="Total Devices"
          value={fleet.total_devices.toLocaleString()}
          accent="#0984e3"
        />
        <SummaryCard
          title="Compliance Rate"
          value={`${fleet.compliance_rate_pct}%`}
          accent="#00b894"
        />
        <SummaryCard
          title="Non-Compliant"
          value={noncompliant.total_noncompliant}
          accent="#d63031"
        />
      </div>

      {/* OS breakdown table */}
      <h2 style={{ fontSize: 18, marginBottom: 12 }}>Devices by OS</h2>
      <table
        style={{
          width: "100%",
          borderCollapse: "collapse",
          background: "#fff",
          borderRadius: 8,
          overflow: "hidden",
          boxShadow: "0 1px 3px rgba(0,0,0,0.08)",
          marginBottom: 32,
        }}
      >
        <thead>
          <tr style={{ background: "#f5f6fa", textAlign: "left" }}>
            <th style={{ padding: "10px 16px" }}>OS</th>
            <th style={{ padding: "10px 16px" }}>Count</th>
            <th style={{ padding: "10px 16px" }}>Managed By</th>
            <th style={{ padding: "10px 16px" }}>Compliant</th>
            <th style={{ padding: "10px 16px" }}>Non-Compliant</th>
          </tr>
        </thead>
        <tbody>
          {fleet.by_os.map((os) => (
            <tr key={os.os} style={{ borderTop: "1px solid #f0f0f0" }}>
              <td style={{ padding: "10px 16px", fontWeight: 500 }}>{os.os}</td>
              <td style={{ padding: "10px 16px" }}>{os.count}</td>
              <td style={{ padding: "10px 16px" }}>{os.managed_by}</td>
              <td style={{ padding: "10px 16px", color: "#00b894" }}>
                {os.compliant}
              </td>
              <td
                style={{
                  padding: "10px 16px",
                  color: os.noncompliant > 0 ? "#d63031" : "#00b894",
                }}
              >
                {os.noncompliant}
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      {/* Non-compliant device list */}
      <h2 style={{ fontSize: 18, marginBottom: 12 }}>Non-Compliant Devices</h2>
      <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
        {noncompliant.devices.map((d) => (
          <div
            key={d.device_name}
            style={{
              background: "#fff",
              borderRadius: 8,
              padding: 16,
              boxShadow: "0 1px 3px rgba(0,0,0,0.08)",
              borderLeft: "3px solid #d63031",
            }}
          >
            <div
              style={{
                display: "flex",
                justifyContent: "space-between",
                marginBottom: 4,
              }}
            >
              <strong>{d.device_name}</strong>
              <span style={{ fontSize: 13, color: "#636e72" }}>
                {d.managed_by}
              </span>
            </div>
            <div style={{ fontSize: 14, color: "#636e72", marginBottom: 8 }}>
              {d.user} &middot; {d.os} &middot; Last check-in:{" "}
              {new Date(d.last_check_in).toLocaleDateString()}
            </div>
            <ul style={{ margin: 0, paddingLeft: 20 }}>
              {d.issues.map((issue, i) => (
                <li key={i} style={{ fontSize: 14, color: "#d63031" }}>
                  {issue}
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </div>
  );
}
