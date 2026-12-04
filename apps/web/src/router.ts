import { useEffect, useState } from "react";

export type Route = "documents" | "upload" | "search" | "audit" | "proofs" | "access" | "deletions" | "roles" | "types" | "people" | "account";

const ROUTES: Route[] = ["documents", "upload", "search", "audit", "proofs", "access", "deletions", "roles", "types", "people", "account"];

export function parseHash(hash: string): Route {
  const name = hash.replace(/^#\/?/, "").split(/[/?]/)[0];
  return (ROUTES as string[]).includes(name) ? (name as Route) : "documents";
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
