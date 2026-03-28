/**
 * API client with base URL configuration and auth header injection.
 *
 * In production the access token comes from MSAL.js after the user
 * authenticates via Entra ID. For local development, no token is
 * required (the backend skips auth in debug mode).
 */

const BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

/** Retrieve the current access token. Replace with MSAL.js in production. */
function getAccessToken(): string | null {
  // Stub: in production, call msalInstance.acquireTokenSilent() here
  return null;
}

/**
 * Typed fetch wrapper that handles JSON parsing, auth headers,
 * and basic error handling.
 */
export async function apiFetch<T>(path: string): Promise<T> {
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
  };

  const token = getAccessToken();
  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  const response = await fetch(`${BASE_URL}${path}`, { headers });

  if (!response.ok) {
    throw new Error(`API error: ${response.status} ${response.statusText}`);
  }

  return response.json() as Promise<T>;
}
