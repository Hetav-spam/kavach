import { describe, expect, it } from "vitest";
import { desktopPlatform, keyCapture, normaliseServer } from "./protect";

describe("normaliseServer", () => {
  it("adds https and keeps only the origin", () => {
    expect(normaliseServer("vaqard.vaquah.in")).toBe("https://vaqard.vaquah.in");
    expect(normaliseServer(" https://vaqard.vaquah.in/app/#/documents ")).toBe("https://vaqard.vaquah.in");
    expect(normaliseServer("https://docs.example.com:8443/")).toBe("https://docs.example.com:8443");
  });
  it("refuses plain http except for a local server, and junk", () => {
    expect(normaliseServer("http://vaqard.vaquah.in")).toBeNull();
    expect(normaliseServer("http://localhost:8000")).toBe("http://localhost:8000");
    expect(normaliseServer("")).toBeNull();
    expect(normaliseServer("not a host")).toBeNull();
    expect(normaliseServer("intranet")).toBeNull();
    expect(normaliseServer("https://user:pw@example.com")).toBeNull();
    expect(normaliseServer("javascript:alert(1)")).toBeNull();
  });
});

describe("capture helpers", () => {
  it("maps desktop OS names, unknown as linux", () => {
    expect(desktopPlatform("windows")).toBe("windows");
    expect(desktopPlatform("macos")).toBe("macos");
    expect(desktopPlatform("freebsd")).toBe("linux");
  });
  it("recognises PrintScreen and print shortcuts", () => {
    expect(keyCapture({ key: "PrintScreen" })).toBe("print_key");
    expect(keyCapture({ key: "p", ctrlKey: true })).toBe("print");
    expect(keyCapture({ key: "P", metaKey: true })).toBe("print");
    expect(keyCapture({ key: "4", metaKey: true, shiftKey: true })).toBe("print_key");
    expect(keyCapture({ key: "p" })).toBeNull();
  });
});
