import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { api, auditOutcome, ApiError } from "./api";
import { docIdFromHash, docLink, parseHash } from "./router";

describe("file links (#/doc/<id>)", () => {
  it("routes a file link to the link page", () => {
    expect(parseHash("#/doc/3f2a9c")).toBe("doc");
    expect(docIdFromHash("#/doc/3f2a9c")).toBe("3f2a9c");
  });
  it("falls back to documents when the link has no id", () => {
    expect(parseHash("#/doc")).toBe("documents");
    expect(parseHash("#/doc/")).toBe("documents");
    expect(docIdFromHash("#/documents")).toBeNull();
  });
  it("builds a link that round-trips, escaping odd ids", () => {
    const link = docLink("a b/c", "https://kavach.example/app");
    expect(link).toBe("https://kavach.example/app#/doc/a%20b%2Fc");
    expect(docIdFromHash(link.slice(link.indexOf("#")))).toBe("a b/c");
  });
});

describe("audit outcome (allowed or denied)", () => {
  it("marks views and downloads as allowed", () => {
    expect(auditOutcome({ action: "view", detail: "allowed" })).toBe("allowed");
    expect(auditOutcome({ action: "download", detail: "allowed; watermarked" })).toBe("allowed");
  });
  it("marks refused file access as denied, whichever form the row takes", () => {
    expect(auditOutcome({ action: "view_denied", detail: "denied: outside role scope" })).toBe("denied");
    expect(auditOutcome({ action: "download_denied", detail: "denied: no such document" })).toBe("denied");
    expect(auditOutcome({ action: "denied", detail: "outside role scope" })).toBe("denied");
  });
  it("gives no outcome to non-access actions", () => {
    expect(auditOutcome({ action: "login", detail: "" })).toBeNull();
    expect(auditOutcome({ action: "search", detail: 'q="bonus" scope=own results=1' })).toBeNull();
  });
});

describe("api calls for the change", () => {
  const memoryStorage = () => {
    const m = new Map<string, string>();
    return { getItem: (k: string) => m.get(k) ?? null, setItem: (k: string, v: string) => void m.set(k, v), removeItem: (k: string) => void m.delete(k) };
  };
  beforeEach(() => {
    vi.stubGlobal("sessionStorage", memoryStorage());
    vi.stubGlobal("localStorage", memoryStorage());
  });
  afterEach(() => vi.unstubAllGlobals());

  it("sends the outcome filter to the audit endpoint", async () => {
    const fetchMock = vi.fn(async () => new Response(JSON.stringify({ total: 0, entries: [] }), { status: 200 }));
    vi.stubGlobal("fetch", fetchMock);
    await api.audit(50, 0, "", "denied");
    expect(String((fetchMock.mock.calls[0] as unknown[])[0])).toBe("/api/audit?limit=50&offset=0&outcome=denied");
  });

  it("surfaces a refused file link as a 403 ApiError", async () => {
    vi.stubGlobal("fetch", vi.fn(async () => new Response(JSON.stringify({ detail: "Not allowed for your role" }), { status: 403 })));
    const err = await api.fileBlob("someone-elses-file", "view", { silent: true }).catch((e: unknown) => e);
    expect(err).toBeInstanceOf(ApiError);
    expect((err as ApiError).status).toBe(403);
  });
});

describe("security pages (insider_alerts, breach_kit, leak_tracer)", () => {
  it("routes to the new admin pages and nowhere else", () => {
    expect(parseHash("#/alerts")).toBe("alerts");
    expect(parseHash("#/incidents")).toBe("incidents");
    expect(parseHash("#/trace")).toBe("trace");
    expect(parseHash("#/decoys")).toBe("documents");
  });
});

describe("role tiers (company-named roles)", () => {
  it("goes by what a role can do, not its name", async () => {
    const { tierOf } = await import("./api");
    expect(tierOf({ permissions: ["doc.read", "roles.manage"] })).toBe("admin");
    expect(tierOf({ permissions: ["doc.read", "upload.request"] })).toBe("hr");
    expect(tierOf({ permissions: ["doc.read", "doc.view"] })).toBe("employee");
    expect(tierOf(null)).toBe("employee");
  });
});
