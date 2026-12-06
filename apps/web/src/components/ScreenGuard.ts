// Screen protection around an open document (docs/runbooks/native-apps.md). The native apps block capture at the
// window level; this adds what a page can do everywhere: hide the document when the window loses focus, when a
// capture key is pressed or a recorder runs (desktop app), block printing, and audit every attempt.
import { useEffect, useState } from "react";
import { api } from "../api";
import { useAuth } from "../auth";
import { isNativeApp, nativePlatform, onNativeCapture, runningRecorders } from "../native";
import { keyCapture } from "../protect";

let openDoc: string | null = null;

/** Wire the app-wide native reports (iPhone/iPad screenshots and recordings) once at start-up. */
export function startNativeCaptureAudit(): void {
  onNativeCapture((kind) => void api.reportCapture(kind, openDoc));
}

export type Shield = null | "focus" | "capture" | "recorder";

export function useScreenGuard(docId: string): { guarded: boolean; shield: Shield } {
  const { config } = useAuth();
  const guarded = isNativeApp() || !!config?.features.screen_protect;
  const [shield, setShield] = useState<Shield>(null);

  useEffect(() => {
    if (!guarded) return;
    openDoc = docId;
    document.body.classList.add("screen-guard");
    let flash: number | undefined;
    let recorderReported = false;

    const focus = () => setShield((s) => (s === "focus" ? null : s));
    const blur = () => setShield((s) => s ?? "focus");
    const visibility = () => (document.hidden ? blur() : focus());
    const onKey = (e: KeyboardEvent) => {
      const kind = keyCapture(e);
      if (!kind) return;
      if (kind === "print") e.preventDefault();
      setShield("capture");
      clearTimeout(flash);
      flash = window.setTimeout(() => setShield((s) => (s === "capture" ? null : s)), 2000);
      if ((kind === "print") === (e.type === "keydown")) void api.reportCapture(kind, docId); // once per press
    };
    const onPrint = () => void api.reportCapture("print", docId);
    const noMenu = (e: MouseEvent) => {
      if ((e.target as Element | null)?.closest?.(".viewer")) e.preventDefault(); // no "Save image as" / "Copy image"
    };

    // Desktop app: a running screen recorder hides the document (macOS and Linux can't block capture).
    const checkRecorders = async () => {
      const found = await runningRecorders();
      if (found.length) {
        setShield("recorder");
        if (!recorderReported) void api.reportCapture("recorder", docId, found.join(", "));
        recorderReported = true;
      } else {
        setShield((s) => (s === "recorder" ? null : s));
      }
    };
    const desktop = ["windows", "macos", "linux"].includes(nativePlatform() ?? "");
    const poll = desktop ? window.setInterval(checkRecorders, 3000) : undefined;
    if (desktop) void checkRecorders();

    addEventListener("blur", blur);
    addEventListener("focus", focus);
    document.addEventListener("visibilitychange", visibility);
    // PrintScreen fires only keyup in most browsers; Ctrl/Cmd+P must be stopped on keydown.
    addEventListener("keydown", onKey, true);
    addEventListener("keyup", onKey, true);
    addEventListener("beforeprint", onPrint);
    addEventListener("contextmenu", noMenu);
    return () => {
      openDoc = null;
      document.body.classList.remove("screen-guard");
      clearTimeout(flash);
      clearInterval(poll);
      removeEventListener("blur", blur);
      removeEventListener("focus", focus);
      document.removeEventListener("visibilitychange", visibility);
      removeEventListener("keydown", onKey, true);
      removeEventListener("keyup", onKey, true);
      removeEventListener("beforeprint", onPrint);
      removeEventListener("contextmenu", noMenu);
    };
  }, [guarded, docId]);

  return { guarded, shield };
}

export const SHIELD_TEXT: Record<Exclude<Shield, null>, string> = {
  focus: "Hidden while Vaqard is in the background. Click here to show it again.",
  capture: "Hidden: screen capture is not allowed for documents. This attempt was recorded.",
  recorder: "Hidden while a screen recorder is running. Close it to see the document. This was recorded.",
};
