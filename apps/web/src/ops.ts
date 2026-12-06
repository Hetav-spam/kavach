// Commercial features (API: apps/api/vaqard/ops.py). Each call exists only when its VAQARD_FEATURES flag is on.
import { json, post, raw, tokenStore } from "./api";

export interface UsageSummary {
  days: number;
  events: number;
  people: number;
  daily: { day: string; events: number; people: number }[];
  top_actions: { name: string; count: number; people: number }[];
  screens: { screen: string; views: number; people: number }[];
  roles: { role: string; events: number; people: number }[];
}

export interface ExperimentVariant {
  variant: string;
  views: number;
  conversions: number;
  rate: number;
  p_value: number | null;
}

export interface ExperimentResult {
  experiment: string;
  variants: ExperimentVariant[];
  winner: string | null;
  min_views: number;
  alpha: number;
}

export interface SupportTicket {
  ref: string;
  ts: string;
  username: string;
  role: string;
  kind: "help" | "bug" | "idea";
  subject: string;
  page: string;
  emailed: number;
}

export interface SalesLead {
  id: number;
  ts: string;
  name: string;
  email: string;
  company: string;
  employees: number;
  phone: string;
  plan: string;
  message: string;
  emailed: number;
}

export interface DataRequest {
  id: number;
  employee_id: string;
  employee_name?: string | null;
  username?: string;
  kind: "export" | "erase";
  note: string;
  status: "pending" | "done" | "rejected";
  created_at: string;
  decided_by?: string | null;
  decided_at: string | null;
  reason: string;
}

export const ops = {
  usage: (days = 30) => json<UsageSummary>(`/analytics/summary?days=${days}`),
  experiments: () => json<ExperimentResult[]>("/experiments"),
  tickets: () => json<SupportTicket[]>("/support/tickets"),
  leads: () => json<SalesLead[]>("/sales/leads"),

  openTicket: (t: { kind: SupportTicket["kind"]; subject: string; message: string; page: string; client: string }) =>
    json<{ ref: string; emailed: boolean }>("/support", post(t), { silent: true }),

  invite: (username: string) => json<void>(`/users/${encodeURIComponent(username)}/invite`, post(), { silent: true }),
  forgot: (login: string) => json<void>("/auth/forgot", post({ login }), { silent: true }),
  checkLink: (token: string) =>
    json<{ purpose: "invite" | "reset"; name: string; username: string }>("/auth/link", post({ token }), { silent: true }),
  setPassword: (token: string, password: string) =>
    json<void>("/auth/set-password", post({ token, password }), { silent: true }),

  myDataRequests: () => json<DataRequest[]>("/me/data-requests"),
  askData: (kind: DataRequest["kind"], note: string) =>
    json<DataRequest>("/me/data-requests", post({ kind, note }), { silent: true }),
  dataRequests: () => json<DataRequest[]>("/data-requests"),
  rejectData: (id: number, reason: string) => json<unknown>(`/data-requests/${id}/reject`, post({ reason }), { silent: true }),
  exportZip: async (employeeId: string) => (await raw(`/employees/${encodeURIComponent(employeeId)}/export.zip`)).blob(),
  erase: (employeeId: string, confirm: string) =>
    json<{ documents_shredded: number; accounts_closed: number }>(`/employees/${encodeURIComponent(employeeId)}/erase`,
      post({ confirm }), { silent: true }),
};

// ---------------------------------------------------------------- in-app action tracking (flag: analytics)

/** Event names the server accepts: lower-case words, dots and underscores. Never put names, ids or search terms in one. */
export const EVENT_NAME = /^[a-z][a-z0-9_.]{1,47}$/;

/** "view.documents" on each screen change, plus "click.<data-track>" for buttons marked with data-track. */
export function startTracking(screen: () => string): () => void {
  let queue: { name: string; screen: string }[] = [];
  const add = (name: string) => {
    if (EVENT_NAME.test(name) && queue.length < 200) queue.push({ name, screen: screen() });
  };
  const flush = () => {
    if (!queue.length || !tokenStore.get()) return;
    const events = queue.splice(0, 50);
    // keepalive lets the last batch leave while the tab closes; failures are dropped (tracking is best effort).
    fetch("/api/events", {
      method: "POST", keepalive: true, body: JSON.stringify({ events }),
      headers: { "Content-Type": "application/json", Authorization: `Bearer ${tokenStore.get()}` },
    }).catch(() => undefined);
  };
  const onClick = (e: MouseEvent) => {
    const el = (e.target as HTMLElement | null)?.closest<HTMLElement>("[data-track]");
    if (el?.dataset.track) add(`click.${el.dataset.track}`);
  };
  const onRoute = () => add(`view.${screen()}`);
  const onHide = () => document.visibilityState === "hidden" && flush();
  onRoute();
  document.addEventListener("click", onClick, true);
  window.addEventListener("hashchange", onRoute);
  document.addEventListener("visibilitychange", onHide);
  const timer = window.setInterval(flush, 15_000);
  return () => {
    flush();
    queue = [];
    document.removeEventListener("click", onClick, true);
    window.removeEventListener("hashchange", onRoute);
    document.removeEventListener("visibilitychange", onHide);
    window.clearInterval(timer);
  };
}

// ---------------------------------------------------------------- browser error reports (flag: error_reports)

/** Send uncaught errors to the API, which scrubs them and forwards them to GlitchTip. At most 10 per page load. */
export function startErrorReports(): () => void {
  let sent = 0;
  const report = (message: string, stack = "") => {
    if (sent++ >= 10) return;
    void fetch("/api/client-errors", {
      method: "POST", keepalive: true, headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: message.slice(0, 500), stack: stack.slice(0, 4000), path: location.pathname,
        ua: navigator.userAgent.slice(0, 200) }),
    }).catch(() => undefined);
  };
  const onError = (e: ErrorEvent) => report(e.message || "Script error", e.error instanceof Error ? e.error.stack : "");
  const onRejection = (e: PromiseRejectionEvent) => {
    const r = e.reason;
    if (r && typeof r === "object" && "status" in r) return; // API errors are already handled and shown to the user
    report(r instanceof Error ? r.message : String(r), r instanceof Error ? r.stack : "");
  };
  window.addEventListener("error", onError);
  window.addEventListener("unhandledrejection", onRejection);
  return () => {
    window.removeEventListener("error", onError);
    window.removeEventListener("unhandledrejection", onRejection);
  };
}
