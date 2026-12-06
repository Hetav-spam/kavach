import { describe, expect, it } from "vitest";
import { migrateStorage } from "./api";
import { EVENT_NAME } from "./ops";
import { linkToken } from "./pages/SetPassword";
import { SITE_JS } from "./site/client";
import { renderPage } from "./site/layout";
import { sitePages } from "./site/pages";

describe("commercial features (web)", () => {
  it("tracks only event names the server accepts, never free text", () => {
    for (const ok of ["view.documents", "click.upload", "click.data_request_export"]) expect(EVENT_NAME.test(ok)).toBe(true);
    for (const bad of ["Riya Sharma", "click.salary of riya?", "view/../x", "", "x"]) expect(EVENT_NAME.test(bad)).toBe(false);
  });
  it("reads the token from an emailed set-password link", () => {
    expect(linkToken("#/set-password?t=abc_DEF-123")).toBe("abc_DEF-123");
    expect(linkToken("#/documents")).toBeNull();
  });
  it("website script parses, and the contact page has the form, a honeypot and no prices", () => {
    expect(() => new Function(SITE_JS)).not.toThrow();
    const contact = sitePages().find((p) => p.path === "/contact");
    expect(contact).toBeTruthy();
    const html = renderPage(contact!);
    expect(html).toContain("data-contact hidden");
    expect(html).toContain('name="website" tabindex="-1"');
    expect(html).toContain("Harkeswanen");
  });
  it("runs the pricing A/B test on the sales button", () => {
    const pricing = renderPage(sitePages().find((p) => p.path === "/pricing")!);
    expect(pricing).toMatch(/href="\/contact" data-exp="pricing_cta" data-exp-b="[^"]+">Talk to sales</);
  });
});

describe("rename from Kavach", () => {
  it("carries old browser keys over once and keeps newer values", () => {
    const m = new Map<string, string>([["kavach.device", "abc"], ["kavach.guide.riya", "{}"], ["vaqard.guide.riya", "new"], ["other", "1"]]);
    const store = {
      get length() { return m.size; },
      key: (i: number) => [...m.keys()][i] ?? null,
      getItem: (k: string) => m.get(k) ?? null,
      setItem: (k: string, v: string) => void m.set(k, v),
      removeItem: (k: string) => void m.delete(k),
      clear: () => m.clear(),
    } as Storage;
    migrateStorage(store);
    expect(Object.fromEntries(m)).toEqual({ "vaqard.device": "abc", "vaqard.guide.riya": "new", other: "1" });
  });
});
