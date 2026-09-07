import type { QueryClient } from "@tanstack/react-query";

type SessionStatus = "active" | "expired" | "logged-out" | "authenticating";
export type SessionSnapshot = Readonly<{ version: number; status: SessionStatus }>;
type SessionBoundary = { snapshot: SessionSnapshot; listeners: Set<() => void> };
const boundaries = new WeakMap<QueryClient, SessionBoundary>();

function boundaryFor(client: QueryClient): SessionBoundary {
  let boundary = boundaries.get(client);
  if (!boundary) {
    boundary = { snapshot: { version: 0, status: "active" }, listeners: new Set() };
    boundaries.set(client, boundary);
  }
  return boundary;
}

export function getSessionSnapshot(client: QueryClient): SessionSnapshot {
  return boundaryFor(client).snapshot;
}

export function subscribeSession(client: QueryClient, listener: () => void): () => void {
  const boundary = boundaryFor(client);
  boundary.listeners.add(listener);
  return () => { boundary.listeners.delete(listener); };
}

/** This is a rendering/cache boundary, not an independent authentication source. */
export function clearSessionCache(
  client: QueryClient,
  status: Exclude<SessionStatus, "active">,
): number {
  const boundary = boundaryFor(client);
  boundary.snapshot = { version: boundary.snapshot.version + 1, status };
  boundary.listeners.forEach((listener) => listener());
  void client.cancelQueries();
  client.clear();
  return boundary.snapshot.version;
}

export function activateSession(client: QueryClient, version: number): boolean {
  const boundary = boundaryFor(client);
  if (boundary.snapshot.version !== version) return false;
  boundary.snapshot = { version, status: "active" };
  boundary.listeners.forEach((listener) => listener());
  return true;
}
