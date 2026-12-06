import { useEffect, useState } from "react";

export type Route = "documents" | "upload" | "search" | "audit" | "proofs" | "access" | "deletions" | "roles" | "types" | "people" | "approvals" | "account" | "alerts" | "incidents" | "trace" | "doc" | "insights";

const ROUTES: Route[] = ["documents", "upload", "search", "audit", "proofs", "access", "deletions", "roles", "types", "people", "approvals", "account", "alerts", "incidents", "trace", "doc", "insights"];

export function parseHash(hash: string): Route {
  const name = hash.replace(/^#\/?/, "").split(/[/?]/)[0];
  if (name === "doc") return docIdFromHash(hash) ? "doc" : "documents";
  return (ROUTES as string[]).includes(name) ? (name as Route) : "documents";
}

/** The document id in a file link (`#/doc/<id>`), or null. */
export function docIdFromHash(hash: string): string | null {
  const m = /^#\/?doc\/([^/?#]+)/.exec(hash);
  if (!m) return null;
  try {
    return decodeURIComponent(m[1]);
  } catch {
    return null;
  }
}

/** Shareable link to one document. Opening it still goes through the server's role check. */
export function docLink(id: string, base = `${location.origin}${location.pathname}`): string {
  return `${base}#/doc/${encodeURIComponent(id)}`;
}

export function navigate(route: Route) {
  location.hash = `#/${route}`;
}

export function useRoute(): Route {
  const [route, setRoute] = useState<Route>(() => parseHash(location.hash));
  useEffect(() => {
    const onChange = () => setRoute(parseHash(location.hash));
    window.addEventListener("hashchange", onChange);
    return () => window.removeEventListener("hashchange", onChange);
  }, []);
  return route;
}
