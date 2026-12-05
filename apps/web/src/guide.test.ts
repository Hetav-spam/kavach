import { describe, expect, it } from "vitest";
import type { Progress } from "./api";
import { parseGuide, tourSteps } from "./guide";
import { nextCheck, progressNews } from "./progress";

describe("tourSteps", () => {
  const all = ["documents", "search", "upload", "audit", "proofs", "people", "access", "account"] as const;
  it("has the spec's step counts per role (HR 6, admin 7, employee 4)", () => {
    expect(tourSteps({ role: "hr", routes: [...all], watermark: true })).toHaveLength(6);
    expect(tourSteps({ role: "admin", routes: [...all], watermark: true })).toHaveLength(7);
    expect(tourSteps({ role: "employee", routes: [...all], watermark: true })).toHaveLength(4);
  });
  it("only points at pages the user can open and ends on the Guide button", () => {
    const emp = tourSteps({ role: "employee", routes: ["documents", "search"], watermark: false }).map((s) => s.target);
    expect(emp).toEqual(["nav-documents", "btn-download", "btn-guide"]);
    const admin = tourSteps({ role: "admin", routes: ["documents", "search", "upload"], watermark: false }).map((s) => s.target);
    expect(admin).not.toContain("nav-security");
    expect(admin.at(-1)).toBe("btn-guide");
  });
  it("mentions the watermark only when it is on", () => {
    const step = (watermark: boolean) =>
      tourSteps({ role: "employee", routes: ["documents"], watermark }).find((s) => s.target === "btn-download");
    expect(step(true)?.title).toContain("watermark");
    expect(step(false)?.title).not.toContain("watermark");
  });
});

describe("parseGuide", () => {
  it("survives missing or broken storage", () => {
    expect(parseGuide(null).seen).toBeNull();
    expect(parseGuide("{not json").tips).toEqual([]);
    expect(parseGuide('{"tourDone":true,"tips":["search",3],"seen":["task:x"]}')).toEqual({
      tourDone: true, tips: ["search"], seen: ["task:x"], checklistHidden: false,
    });
  });
});

const progress = (done: string[], milestones: string[] = []): Progress => ({
  tasks: ["a", "b", "c"].map((id) => ({ id, label: id.toUpperCase(), done: done.includes(id), at: null, hint: "", href: "#/" })),
  done: done.length,
  total: 3,
  health: { score: 60, passed: 2, checks: [
    { id: "x", label: "X", points: 10, ok: false, href: "#/", action: "Fix X" },
    { id: "y", label: "Y", points: 20, ok: false, href: "#/", action: "Fix Y" },
  ] },
  milestones: ["m1", "m2"].map((id) => ({ id, label: id, done: milestones.includes(id), earned: null, progress: null })),
  streak: null,
});

describe("progressNews", () => {
  it("celebrates nothing on the first load", () => {
    const n = progressNews(null, progress(["a"], ["m1"]));
    expect(n.steps).toEqual([]);
    expect(n.card).toBeNull();
    expect(n.seen).toEqual(["task:a", "ms:m1"]);
  });
  it("toasts a new step once, and gives the card for the first milestone", () => {
    const n = progressNews(["task:a"], progress(["a", "b"], ["m1"]));
    expect(n.steps.map((s) => s.id)).toEqual(["b"]);
    expect(n.card).toEqual({ kind: "milestone", milestone: expect.objectContaining({ id: "m1" }) });
    expect(progressNews(n.seen, progress(["a", "b"], ["m1"])).steps).toEqual([]);
  });
  it("gives the complete card when the last step lands", () => {
    expect(progressNews(["task:a", "task:b", "ms:m1"], progress(["a", "b", "c"], ["m1"])).card).toEqual({ kind: "complete" });
  });
  it("picks the failing check worth the most points", () => {
    expect(nextCheck(progress([]))?.id).toBe("y");
  });
});
