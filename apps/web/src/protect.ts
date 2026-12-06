// Screenshot protection helpers with no browser or native imports, so they are unit-tested in node (protect.test.ts).

export type NativePlatform = "android" | "ios" | "windows" | "macos" | "linux";
export type ProtectedViewing = "anywhere" | "apps" | "strong";
export type CaptureKind = "screenshot" | "recording" | "recorder" | "print_key" | "print";

export const PROTECTED_VIEWING: { value: ProtectedViewing; label: string; hint: string }[] = [
  { value: "anywhere", label: "Anywhere", hint: "Documents open in the browser and in the apps." },
  {
    value: "apps",
    label: "Apps only",
    hint: "Documents open only in the Vaqard apps (Android, iPhone, iPad, Windows, macOS, Linux). The browser shows a refusal.",
  },
  {
    value: "strong",
    label: "Strongest apps",
    hint: "Only the apps that really block screenshots: Android, iPhone, iPad and Windows. macOS, Linux and the browser are refused.",
  },
];

/**
 * The company server address typed into a native app, as an origin ("https://vaqard.vaquah.in"), or null if invalid.
 * HTTPS only, except a server on this computer (http://localhost) for development.
 */
export function normaliseServer(input: string): string | null {
  let text = input.trim();
  if (!text) return null;
  if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(text)) text = `https://${text}`;
  let url: URL;
  try {
    url = new URL(text);
  } catch {
    return null;
  }
  const local = url.hostname === "localhost" || url.hostname === "127.0.0.1";
  if (url.protocol !== "https:" && !(url.protocol === "http:" && local)) return null;
  if (url.username || url.password || (!url.hostname.includes(".") && !local)) return null;
  return url.origin;
}

/** Desktop OS name from the Tauri shell, mapped to a platform. Unknown counts as Linux (the weakest protection). */
export function desktopPlatform(os: string): NativePlatform {
  return os === "windows" || os === "macos" ? os : "linux";
}

/** What a key press means for capture protection, if anything. */
export function keyCapture(e: { key: string; ctrlKey?: boolean; metaKey?: boolean; shiftKey?: boolean }): CaptureKind | null {
  if (e.key === "PrintScreen") return "print_key";
  const mod = e.ctrlKey || e.metaKey;
  if (mod && e.key.toLowerCase() === "p") return "print";
  // macOS screenshot shortcuts (Cmd+Shift+3/4/5) reach the page only sometimes; log them when they do.
  if (e.metaKey && e.shiftKey && ["3", "4", "5"].includes(e.key)) return "print_key";
  return null;
}
