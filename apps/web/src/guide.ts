/**
 * In-app guide (KAVACH_FEATURES=guide), as in Invaq: a first-run spotlight tour over the real controls, one tip per
 * main screen, and a small per-user store. The overlay is components/Guide.tsx, the drawer components/GuideDrawer.tsx.
 * Only "tour done", "tips seen" and "already celebrated" live here; progress itself comes from the server.
 */
import { useSyncExternalStore } from "react";
import type { Route } from "./router";

/** data-tour anchor ids from the design spec (components/Tour). */
export type Anchor =
  | "nav-documents" | "btn-upload" | "nav-search" | "brand-facts" | "nav-audit" | "menu-people" | "nav-security"
  | "nav-access" | "btn-download" | "btn-guide";

export interface TourStep {
  target: Anchor;
  title: string;
  body: string;
}

interface StepContext {
  role: string;
  routes: Route[];
  watermark: boolean;
}

/** The role's tour (HR 6, admin 7, employee 4), keeping only steps whose page this user can open. */
export function tourSteps({ role, routes, watermark }: StepContext): TourStep[] {
  const has = (r: Route) => routes.includes(r);
  const guide: TourStep = {
    target: "btn-guide",
    title: "Find this again",
    body: "The Guide holds your setup checklist, this tour and short articles on how Vaqard works. Press ? to open it.",
  };
  if (role === "employee") {
    const steps: (TourStep | false)[] = [
      { target: "nav-documents", title: "My documents", body: "Your HR files: offer letters, payslips, appraisals. Only you, HR for your department and admins can open them." },
      has("access") && { target: "nav-access", title: "Who opened my files", body: "Every view and download of your files, by whom and when, straight from the audit log." },
      {
        target: "btn-download",
        title: watermark ? "Copies carry your name as a watermark" : "Download a copy",
        body: watermark
          ? "A downloaded PDF is stamped with your name and the time, and the download is recorded."
          : "Downloads are decrypted for you on the server and recorded in the audit log.",
      },
      guide,
    ];
    return steps.filter((s): s is TourStep => !!s);
  }
  const admin = role === "admin";
  const steps: (TourStep | false)[] = [
    { target: "nav-documents", title: admin ? "Every department's vault" : "Your department's vault", body: admin ? "All documents across the company. Each one is encrypted with its own key before it is stored." : "The files HR can open for your department. Each one is encrypted with its own key, and every view is logged." },
    has("upload") && { target: "btn-upload", title: "Every file is locked before it is saved", body: `Upload a PDF, Word file or scan${admin ? " for any department" : ""}. Vaqard encrypts it with its own AES-256 key, reads the text and files it under the right employee.` },
    { target: "nav-search", title: "Search inside scanned files", body: "Text is read from scans at upload, so search finds words in photos and scanned PDFs too. Results only include files you can open." },
    { target: "brand-facts", title: "Proof, not promises", body: "These facts are live: the cipher, the post-quantum key wrap and the last audit-chain check, straight from the server." },
    !admin && has("audit") && { target: "nav-audit", title: "Every view is recorded", body: "Sign-ins, views, downloads and refusals are chained with SHA3-256. Nobody can edit or delete an entry." },
    admin && has("people") && { target: "menu-people", title: "Add HR staff and employees", body: "People is in the account menu. Add HR for each department, then employees, each with a temporary password." },
    admin && has("proofs") && { target: "nav-security", title: "Seal a signed checkpoint", body: "Security shows the vault-health score and live proofs. A checkpoint signs the chain head with ML-DSA-65." },
    guide,
  ];
  return steps.filter((s): s is TourStep => !!s);
}

/** One tip the first time each main screen opens, after the tour (components/ScreenTip). */
export const TIPS: Partial<Record<Route, { title: string; body: string }>> = {
  search: { title: "Search reads scanned pages too", body: "Text is read from scans at upload. Try a phrase you remember from a letter, such as \"notice period\"." },
  upload: { title: "Vaqard suggests the type; you can change it", body: "Rules read the text first, then the AI model if one is set up, else the type is Other. Change it on Documents at any time." },
  audit: { title: "The audit log can't be edited", body: "Each entry carries the hash of the one before it. Verify chain re-checks every link and the signed checkpoints." },
  proofs: { title: "Seal a checkpoint to prove the log later", body: "A checkpoint is an ML-DSA-65 signature over the chain head. Anyone with the public key can check it later." },
  access: { title: "You can see every view of your files", body: "This list covers documents that belong to you, straight from the audit log, including HR and admin views." },
};

export interface GuideState {
  tourDone: boolean;
  tips: string[];
  /** Task and milestone ids already shown as done; null until the first progress load (nothing is celebrated then). */
  seen: string[] | null;
  /** The compact checklist under the Documents card was hidden. */
  checklistHidden: boolean;
}

const EMPTY: GuideState = { tourDone: false, tips: [], seen: null, checklistHidden: false };
const listeners = new Set<() => void>();
let cache: { key: string; raw: string | null; value: GuideState } = { key: "", raw: null, value: EMPTY };

const storageKey = (username: string) => `kavach.guide.${username}`;
const strings = (v: unknown) => (Array.isArray(v) ? v.filter((t): t is string => typeof t === "string") : []);

export function parseGuide(raw: string | null): GuideState {
  if (!raw) return EMPTY;
  try {
    const v = JSON.parse(raw) as Partial<Record<keyof GuideState, unknown>>;
    return {
      tourDone: v.tourDone === true,
      tips: strings(v.tips),
      seen: Array.isArray(v.seen) ? strings(v.seen) : null,
      checklistHidden: v.checklistHidden === true,
    };
  } catch {
    return EMPTY;
  }
}

function read(username: string): GuideState {
  const key = storageKey(username);
  let raw: string | null = null;
  try {
    raw = localStorage.getItem(key);
  } catch {
    /* storage blocked: the guide just shows again */
  }
  if (cache.key !== key || cache.raw !== raw) cache = { key, raw, value: parseGuide(raw) };
  return cache.value;
}

export function updateGuide(username: string, patch: Partial<GuideState>) {
  const next = { ...read(username), ...patch };
  try {
    localStorage.setItem(storageKey(username), JSON.stringify(next));
  } catch {
    /* ignore */
  }
  listeners.forEach((l) => l());
}

export const readGuide = read;

const subscribe = (l: () => void) => {
  listeners.add(l);
  return () => void listeners.delete(l);
};

export function useGuide(username: string | undefined): GuideState {
  return useSyncExternalStore(subscribe, () => (username ? read(username) : EMPTY));
}

/** Runs the tour again (Guide drawer). */
export const replayTour = (username: string) => updateGuide(username, { tourDone: false });
