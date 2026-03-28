interface SummaryCardProps {
  title: string;
  value: string | number;
  subtitle?: string;
  /** Optional color accent for the top border */
  accent?: string;
}

/**
 * Reusable metric card for dashboard summary views.
 * Displays a single KPI with optional subtitle context.
 */
export default function SummaryCard({
  title,
  value,
  subtitle,
  accent = "#0984e3",
}: SummaryCardProps) {
  return (
    <div
      style={{
        background: "#fff",
        borderRadius: 8,
        padding: "20px 24px",
        borderTop: `3px solid ${accent}`,
        boxShadow: "0 1px 3px rgba(0,0,0,0.08)",
        minWidth: 200,
        flex: "1 1 200px",
      }}
    >
      <div style={{ fontSize: 13, color: "#636e72", marginBottom: 8 }}>
        {title}
      </div>
      <div style={{ fontSize: 28, fontWeight: 700, color: "#2d3436" }}>
        {value}
      </div>
      {subtitle && (
        <div style={{ fontSize: 12, color: "#b2bec3", marginTop: 4 }}>
          {subtitle}
        </div>
      )}
    </div>
  );
}
