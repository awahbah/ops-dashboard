import { NavLink } from "react-router-dom";
import type { ReactNode } from "react";

interface LayoutProps {
  children: ReactNode;
}

const navItems = [
  { to: "/", label: "Dashboard" },
  { to: "/costs", label: "Cloud Costs" },
  { to: "/fleet", label: "Fleet Status" },
];

/**
 * App shell with a fixed sidebar and scrollable main content area.
 */
export default function Layout({ children }: LayoutProps) {
  return (
    <div style={{ display: "flex", minHeight: "100vh" }}>
      {/* Sidebar */}
      <nav
        style={{
          width: 220,
          background: "#2d3436",
          color: "#dfe6e9",
          padding: "24px 0",
          flexShrink: 0,
        }}
      >
        <div
          style={{
            padding: "0 20px 24px",
            fontSize: 18,
            fontWeight: 700,
            color: "#fff",
            borderBottom: "1px solid #636e72",
            marginBottom: 16,
          }}
        >
          Ops Dashboard
        </div>

        {navItems.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            end={item.to === "/"}
            style={({ isActive }) => ({
              display: "block",
              padding: "10px 20px",
              color: isActive ? "#74b9ff" : "#dfe6e9",
              textDecoration: "none",
              fontWeight: isActive ? 600 : 400,
              background: isActive ? "rgba(116, 185, 255, 0.1)" : "transparent",
              borderLeft: isActive
                ? "3px solid #74b9ff"
                : "3px solid transparent",
            })}
          >
            {item.label}
          </NavLink>
        ))}
      </nav>

      {/* Main content */}
      <main style={{ flex: 1, padding: 32, overflow: "auto" }}>{children}</main>
    </div>
  );
}
