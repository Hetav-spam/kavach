// The native apps (apps/mobile: Capacitor, apps/desktop: Tauri) run this same web app from their own bundle.
// Here: which app we are in, the company server address, and the native screen-protection hooks.
// In a browser every function is a cheap no-op.
import { Capacitor, registerPlugin, type PluginListenerHandle } from "@capacitor/core";
import { invoke, isTauri } from "@tauri-apps/api/core";
import { desktopPlatform, type CaptureKind, type NativePlatform } from "./protect";

const SERVER_KEY = "vaqard.server";
let platform: NativePlatform | null = null;

export const isNativeApp = (): boolean => Capacitor.isNativePlatform() || isTauri();

/** Call once before rendering: resolves the platform (the desktop shell reports its OS). */
export async function initNative(): Promise<void> {
  if (Capacitor.isNativePlatform()) {
    platform = Capacitor.getPlatform() === "ios" ? "ios" : "android";
  } else if (isTauri()) {
    try {
      platform = desktopPlatform((await invoke<{ os: string }>("client_info")).os);
    } catch {
      platform = "linux";
    }
  }
}

/** android | ios | windows | macos | linux inside an app, null in a browser. */
export const nativePlatform = (): NativePlatform | null => platform;

/** Prefix for API calls: "" in the browser (same origin), the company server inside an app. */
export const serverBase = (): string => (isNativeApp() ? localStorage.getItem(SERVER_KEY) ?? "" : "");
export const needsServer = (): boolean => isNativeApp() && !localStorage.getItem(SERVER_KEY);

export function setServer(origin: string | null): void {
  if (origin) localStorage.setItem(SERVER_KEY, origin);
  else localStorage.removeItem(SERVER_KEY);
}

interface ScreenGuardPlugin {
  addListener(event: "capture", cb: (e: { kind: "screenshot" | "recording"; active: boolean }) => void): Promise<PluginListenerHandle>;
}
const ScreenGuard = registerPlugin<ScreenGuardPlugin>("ScreenGuard");

/** iPhone/iPad: screenshots and recording starts reported by the app (CapacitorView.swift). */
export function onNativeCapture(cb: (kind: CaptureKind) => void): void {
  if (platform !== "ios") return;
  void ScreenGuard.addListener("capture", (e) => {
    if (e.kind === "screenshot" || e.active) cb(e.kind);
  });
}

/** Desktop app: names of screen recorders running right now (empty in a browser or on error). */
export async function runningRecorders(): Promise<string[]> {
  if (!isTauri()) return [];
  try {
    return await invoke<string[]>("capture_risk");
  } catch {
    return [];
  }
}
