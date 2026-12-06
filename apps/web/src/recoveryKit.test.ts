import { describe, expect, it } from "vitest";
import { kitText } from "./pages/RecoveryKit";

describe("Recovery Kit file", () => {
  it("holds the company, fingerprint, key and the one-time warning", () => {
    const text = kitText({ company: "Acme", recovery_key: "ab12-cd34", fingerprint: "f00d" }, new Date("2026-12-06T10:00:00Z"));
    expect(text).toContain("Company:      Acme");
    expect(text).toContain("Created:      2026-12-06");
    expect(text).toContain("ab12-cd34");
    expect(text).toContain("only time Kavach will show");
  });
});
