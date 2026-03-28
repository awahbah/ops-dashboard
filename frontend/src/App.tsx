import { Routes, Route, Navigate } from "react-router-dom";
import Layout from "./components/Layout";
import Dashboard from "./pages/Dashboard";
import CloudCosts from "./pages/CloudCosts";
import FleetStatus from "./pages/FleetStatus";

/**
 * Top-level routing. Every route renders inside the shared Layout
 * which provides the sidebar navigation.
 */
export default function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/costs" element={<CloudCosts />} />
        <Route path="/fleet" element={<FleetStatus />} />
        {/* Catch-all redirect */}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </Layout>
  );
}
