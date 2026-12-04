import { describe, expect, it } from "vitest";
import { sanitizeSnippet } from "./sanitize";
import { filenameParts, formatBytes, hexDump, sourceLabel } from "./format";
import { asList, errorMessage, qs } from "./api";

describe("sanitizeSnippet", () => {
  it("keeps <mark> highlights", () => {
    expect(sanitizeSnippet("a <mark>relocation</mark> bonus")).toBe("a <mark>relocation</mark> bonus");
  });
  it("strips other tags and attributes", () => {
    expect(sanitizeSnippet('<script>alert(1)</script><b>x</b><img src=x onerror=alert(1)>')).toBe("alert(1)x");
    expect(sanitizeSnippet('<mark onclick="x">hi</mark>')).toBe("hi</mark>");
  });
  it("escapes a stray unclosed tag", () => {
    expect(sanitizeSnippet("1 <mark>2</mark> <script")).toBe("1 <mark>2</mark> &lt;script");
  });
  it("leaves already-escaped text alone", () => {
    expect(sanitizeSnippet("&lt;b&gt; <mark>ok</mark>")).toBe("&lt;b&gt; <mark>ok</mark>");
  });
});

describe("api helpers", () => {
  it("builds query strings and drops empties", () => {
    expect(qs({ limit: 50, offset: 0, action: "" })).toBe("?limit=50&offset=0");
    expect(qs({ q: "relocation bonus" })).toBe("?q=relocation+bonus");
    expect(qs({})).toBe("");
  });
  it("reads FastAPI error details", () => {
    expect(errorMessage({ detail: "Not allowed" }, "x")).toBe("Not allowed");
    expect(errorMessage({ detail: [{ loc: ["body", "reason"], msg: "required" }] }, "x")).toBe("reason: required");
    expect(errorMessage(null, "fallback")).toBe("fallback");
  });
  it("normalises list responses", () => {
    expect(asList([1, 2])).toEqual([1, 2]);
    expect(asList({ requests: [3] })).toEqual([3]);
    expect(asList(null)).toEqual([]);
  });
});

describe("format helpers", () => {
  it("formats bytes", () => {
    expect(formatBytes(512)).toBe("512 B");
    expect(formatBytes(2048)).toBe("2.0 KB");
  });
  it("renders a hex dump", () => {
    expect(hexDump("4b415641")).toBe("00000000  4b 41 56 41" + " ".repeat(36) + "  |KAVA|");
  });
  it("labels type sources", () => {
    expect(sourceLabel("rules")).toBe("auto");
    expect(sourceLabel("ollama")).toBe("AI");
    expect(sourceLabel("manual")).toBe("manual");
  });
  it("splits filenames at safe wrap points", () => {
    expect(filenameParts("offer_EMP0142.scan.pdf")).toEqual(["offer_", "EMP0142", ".scan", ".pdf"]);
    expect(filenameParts("plain").join("")).toBe("plain");
  });
});
