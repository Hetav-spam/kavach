import { describe, expect, it } from "vitest";
import { parseGuide, tourSteps } from "./guide";
import { setupSteps } from "./progress";

describe("tourSteps", () => {
  it("only points at pages the role can open", () => {
    const emp = tourSteps({ routes: ["documents", "search", "access", "account"], idMasking: false }).map((s) => s.target);
    expect(emp).toEqual(["documents", "search", "access", "account"]);
    const admin = tourSteps({ routes: ["documents", "search", "upload", "audit", "proofs", "account"], idMasking: true });
    expect(admin.map((s) => s.target)).toEqual(["documents", "search", "upload", "audit", "proofs", "account"]);
    expect(admin[2].body).toContain("masks Aadhaar");
  });
  it("mentions masking only when the flag is on", () => {
    const up = tourSteps({ routes: ["upload"], idMasking: false }).find((s) => s.target === "upload");
    expect(up?.body).not.toContain("Aadhaar");
  });
});

describe("parseGuide", () => {
  it("survives missing or broken storage", () => {
    expect(parseGuide(null).tourDone).toBe(false);
    expect(parseGuide("{not json").tips).toEqual([]);
    expect(parseGuide('{"tourDone":true,"tips":["search",3]}')).toEqual({ tourDone: true, tips: ["search"], celebrated: [] });
  });
});

describe("setupSteps", () => {
  it("ticks steps from real facts only", () => {
    const none = setupSteps({ hrAccounts: 0, employees: 0, documents: 0, chainOk: false, checkpoints: 0, tourDone: false });
    expect(none.every((s) => !s.done)).toBe(true);
    const all = setupSteps({ hrAccounts: 1, employees: 3, documents: 1, chainOk: true, checkpoints: 1, tourDone: true });
    expect(all.every((s) => s.done)).toBe(true);
  });
});
