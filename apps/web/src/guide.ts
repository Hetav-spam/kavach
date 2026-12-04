/**
 * In-app guide, as in Invaq (ADR-0012): a first-run spotlight tour over the real controls and a one-time tip per
 * screen. Plain data + a tiny per-user store here; the overlay is components/Guide.tsx. Nothing leaves the browser.
 */
import { useSyncExternalStore } from "react";
import type { Route } from "./router";

export interface TourStep {
  /** The page the step points at, or "account" for the account menu button. */
  target: Route | "account";
  title: string;
  body: string;
}

interface StepContext {
  routes: Route[];
  idMasking: boolean;
}

/** Steps in the order a new user meets them, keeping only pages this role can open. */
export function tourSteps({ routes, idMasking }: StepContext): TourStep[] {
  const has = (r: Route) => routes.includes(r);
  const steps: (TourStep | false)[] = [
    { target: "documents", title: "Your documents", body: "Every file here is encrypted with its own key. You only see the files your role is allowed to open." },
    { target: "search", title: "Search inside files", body: "Search reads the text of scans and PDFs. Results only come from files you can open, and every search is logged." },
    has("upload") && {
      target: "upload",
      title: "Upload",
      body: `Kavach reads the text, detects the document type${idMasking ? ", masks Aadhaar and PAN numbers" : ""} and encrypts the file before it is stored.`,
    },
    has("audit") && { target: "audit", title: "Audit log", body: "Every sign-in, view, download and refusal is chained with SHA3-256 and signed. Nobody can edit or delete it." },
    has("proofs") && { target: "proofs", title: "Security proofs", body: "Run the live checks to show the encryption, the role gate and the audit chain working on this vault." },
    has("access") && { target: "access", title: "Who opened my files", body: "See who opened, downloaded or found your files in search, and when." },
    { target: "account", title: "Your account", body: "Change your password or sign out everywhere here. You can replay this guide from this menu at any time." },
  ];
  return steps.filter((s): s is TourStep => !!s);
}

/** One tip the first time each of these pages opens (after the tour). */
export const TIPS: Partial<Record<Route, { title: string; body: string }>> = {
  search: { title: "Use quotes for exact phrases", body: "Search \"notice period\" with quotes to match the words together. Press / anywhere to jump to search." },
  upload: { title: "Scans work too", body: "Photos and scanned PDFs are read with OCR, so their text is searchable just like digital files." },
  audit: { title: "Verify the chain", body: "Verify re-checks every entry's hash and the signed checkpoints. A single edited row breaks the chain." },
  proofs: { title: "Safe to run any time", body: "The checks are read-only: tamper and edit attempts happen in memory or in a rolled-back transaction." },
  access: { title: "Only your own files", body: "This list only covers documents that belong to you, straight from the audit log." },
};

export interface GuideState {
  tourDone: boolean;
  tips: string[];
  /** Setup milestones already celebrated, so each one is celebrated once. */
  celebrated: string[];
}

const EMPTY: GuideState = { tourDone: false, tips: [], celebrated: [] };
const listeners = new Set<() => void>();
let cache: { key: string; raw: string | null; value: GuideState } = { key: "", raw: null, value: EMPTY };

const storageKey = (username: string) => `kavach.guide.${username}`;

export function parseGuide(raw: string | null): GuideState {
  if (!raw) return EMPTY;
  try {
    const v = JSON.parse(raw) as Partial<GuideState>;
    return {
      tourDone: v.tourDone === true,
      tips: Array.isArray(v.tips) ? v.tips.filter((t) => typeof t === "string") : [],
      celebrated: Array.isArray(v.celebrated) ? v.celebrated.filter((t) => typeof t === "string") : [],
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

const subscribe = (l: () => void) => {
  listeners.add(l);
  return () => void listeners.delete(l);
};

export function useGuide(username: string | undefined): GuideState {
  return useSyncExternalStore(subscribe, () => (username ? read(username) : EMPTY));
}

/** Asks the tour to run again (account menu). */
export const replayTour = (username: string) => updateGuide(username, { tourDone: false });
