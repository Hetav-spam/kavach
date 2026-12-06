// Typed client for the Vaqard HTTP API (see docs/API.md).
import { nativePlatform, serverBase } from "./native";
import type { CaptureKind, ProtectedViewing } from "./protect";

export type SearchScope = "own" | "dept" | "all";

export interface User {
  username: string;
  name: string;
  role: string;
  department: string | null;
  employee_id: string | null;
  permissions: string[];
  search_scope: SearchScope;
  must_change_password?: boolean;
  totp_enabled?: boolean;
  /** Admins must use an authenticator app (VAQARD_ADMIN_2FA). */
  totp_required?: boolean;
  /** The role's display name, as the company named it (e.g. "Head of department"). */
  role_label?: string;
  /** Level on the company's role ladder; higher is more senior. */
  rank?: number;
  /** Actions this role may do only with an approved ticket (approval rules set from above). */
  approvals?: string[];
  /** Open upload requests HR has sent to this person (from /me only). */
  open_upload_requests?: number;
}

/** Which guide and wording a user gets. Roles are named by each company, so this goes by what the role can do. */
export type Tier = "admin" | "hr" | "employee";
export function tierOf(u: Pick<User, "permissions"> | null | undefined): Tier {
  const p = u?.permissions ?? [];
  if (p.includes("roles.manage")) return "admin";
  if (p.includes("doc.upload") || p.includes("upload.request")) return "hr";
  return "employee";
}

export interface Features {
  watermark: boolean;
  retention: boolean;
  two_person_delete: boolean;
  roles_ui: boolean;
  types_ui: boolean;
  proofs_page?: boolean;
  access_view?: boolean;
  id_masking?: boolean;
  guide?: boolean;
  site?: boolean;
  /** Password, then a code emailed to the account, on sign-up and on each new browser. */
  email_otp?: boolean;
  rag_search?: boolean;
  insider_alerts?: boolean;
  breach_kit?: boolean;
  leak_tracer?: boolean;
  split_recovery?: boolean;
  /** Screenshot protection: blur and audit in the browser, protected viewing setting. Native apps always protect. */
  screen_protect?: boolean;
  /** Commercial features (ops.ts): each off unless the install turns it on. */
  analytics?: boolean;
  experiments?: boolean;
  contact_sales?: boolean;
  support?: boolean;
  email_invites?: boolean;
  error_reports?: boolean;
  data_requests?: boolean;
}

export interface InsiderAlert {
  id: number;
  ts: string;
  rule: string;
  severity: "high" | "medium" | "low";
  username: string;
  doc_id: string | null;
  doc_name: string | null;
  detail: string;
  acked_by: string | null;
  acked_at: string | null;
  note: string | null;
}

export interface Decoy {
  doc_id: string;
  filename: string;
  marked_by: string;
  marked_at: string;
}

export interface Incident {
  id: number;
  title: string;
  status: "open" | "closed";
  discovered_at: string;
  started_at: string;
  ended_at: string;
  description: string;
  suspects: string[];
  mitigation: string;
  contact: string;
  board_deadline: string;
  cert_in_deadline: string;
  hours_left: number;
  documents?: { id: string; filename: string; owner_name: string | null; copies_out: number }[];
  people?: { employee_id: string; name: string; email: string | null }[];
  timeline?: AuditEntry[];
}

export interface TraceResult {
  found: boolean;
  chain_ok: boolean;
  match: { code: string; found_by: string; copy: { id: number; ts: string; username: string; action: string; doc_name: string | null } | null } | null;
  candidates: { code: string; found_by: string }[];
}

/** GET /api/me/progress (VAQARD_FEATURES=guide): everything is computed by the server from the audit log. */
export interface ProgressTask {
  id: string;
  label: string;
  done: boolean;
  at: string | null;
  hint: string;
  href: string;
}

export interface HealthCheck {
  id: string;
  label: string;
  points: number;
  ok: boolean;
  href: string;
  action: string;
}

export interface Milestone {
  id: string;
  label: string;
  done: boolean;
  earned: string | null;
  progress: [number, number] | null;
}

export interface Progress {
  tasks: ProgressTask[];
  done: number;
  total: number;
  health: { score: number; passed: number; checks: HealthCheck[] } | null;
  milestones: Milestone[];
  streak: { days: { date: string; on: boolean }[]; current: number } | null;
}

export interface ProofResult {
  name: string;
  criterion: string;
  passed: boolean;
  evidence: string;
}

export interface ProofRun {
  passed: number;
  total: number;
  ran_at: string;
  results: ProofResult[];
}

export interface AccessEntry {
  id: number;
  ts: string;
  username: string;
  role: string;
  action: string;
  doc_id: string;
  doc_name: string | null;
  detail: string;
}

export interface DemoLogin {
  username: string;
  label: string;
  hint: string;
}

export interface AppConfig {
  features: Features;
  company: string;
  setup_needed: boolean;
  /** Admin setting (screen_protect): where documents may open. Null when the feature is off. */
  protected_viewing?: ProtectedViewing | null;
  /** Public install: first-run setup needs the server's VAQARD_SETUP_CODE. */
  setup_code_required?: boolean;
  setup_locked?: boolean;
  recovery_key_pending?: boolean;
  /** Present only when the server runs in demo mode (fictional data). */
  demo: { logins: DemoLogin[] } | null;
  doc_types: string[];
  departments: string[];
  key_wrap: string;
  file_cipher: string;
  audit_chain: string;
  version: string;
}

export type TypeSource = "rules" | "ollama" | "manual" | "fallback";

export interface KDocument {
  id: string;
  filename: string;
  mime: string;
  size: number;
  doc_type: string;
  type_source: TypeSource;
  department: string | null;
  owner_employee_id: string | null;
  owner_name: string | null;
  is_scan: boolean;
  ocr_chars: number;
  uploaded_by: string;
  created_at: string;
  expires_at: string | null;
  delete_pending: boolean;
  /** Uploaded by the document's owner (employee self-submission), not issued by HR. */
  self_submitted?: boolean;
}

export interface Classification {
  doc_type: string;
  source: TypeSource | string;
  confidence: number;
  matched?: string[];
}

export type UploadResult = KDocument & { classification: Classification; masked?: { aadhaar: number; pan: number } | null };

export interface VaultProof {
  path: string;
  size: number;
  head_hex: string;
  entropy_bits_per_byte: number;
  key_wrap: string;
}

export interface SearchHit {
  document: KDocument;
  score: number;
  snippet_html: string;
}

export interface SearchResponse {
  query: string;
  scope: SearchScope;
  total: number;
  results: SearchHit[];
  /** VAQARD_FEATURES=rag_search: which path answered (FTS5 under low load, Haystack RAG under high load). */
  path?: "fts" | "rag";
  cached?: boolean;
  answer?: string | null;
  reason?: string;
}

/** VAQARD_FEATURES=rag_search: which engine answers searches, and why (admin). */
export type SearchMode = "auto" | "always" | "off";
export interface SearchStatus {
  mode: SearchMode;
  path_now: "fts" | "rag";
  reason: string;
  load: { ocr: number; search: number };
  thresholds: { ocr_in_progress: number; concurrent_searches: number };
  gemini: boolean;
  cache: string;
  cache_ttl_seconds: number;
  indexed_documents: number;
}

export interface Employee {
  employee_id: string;
  name: string;
  department: string;
}

export interface AuditEntry {
  id: number;
  ts: string;
  username: string | null;
  role: string | null;
  action: string;
  doc_id: string | null;
  doc_name: string | null;
  detail: string | null;
  prev_hash: string;
  hash: string;
}

export interface AuditPage {
  total: number;
  entries: AuditEntry[];
}

export interface Checkpoint {
  id: number;
  upto_id: number;
  ts: string;
  signature_alg: string;
  valid: boolean;
}

export interface AuditVerify {
  ok: boolean;
  checked: number;
  broken_at: number | null;
  hash_alg: string;
  checkpoints: Checkpoint[];
}

export interface Account {
  username: string;
  name: string;
  role: string;
  department: string;
  employee_id: string | null;
  email?: string | null;
  active: boolean;
  must_change_password: boolean;
  totp_enabled?: boolean;
  locked_until: string | null;
  created_at: string | null;
  role_label?: string;
  rank?: number;
  /** The signed-in manager may change this account (lower level, same department unless they see all). */
  manageable?: boolean;
  /** Actions this person does only after approval from above. */
  approvals?: string[];
  /** True when set for this person rather than taken from their role. */
  approvals_own?: boolean;
}

export interface SetupBody {
  company: string;
  name: string;
  username: string;
  password: string;
  employee_id: string;
  department: string;
  setup_code?: string;
  /** Title of the first account's role, created at the top of the ladder (no built-in administrator). */
  role_label?: string;
  email?: string;
  device_id?: string;
}

export interface DeletionRequest {
  id: number;
  doc_id: string;
  doc_name?: string | null;
  requested_by: string;
  reason: string;
  created_at?: string;
  status?: string;
}

export interface Role {
  name: string;
  label?: string;
  search_scope: SearchScope;
  permissions: string[];
  description?: string;
  /** Position on the ladder: higher is more senior. */
  rank?: number;
  members?: number;
  /** Actions that need a higher-level approval each time (fixed options per level). */
  approvals?: string[];
  /** The signed-in manager may give this role to someone. */
  assignable?: boolean;
  /** The signed-in user may edit this role (roles.manage, at or below their level). */
  editable?: boolean;
}

export interface Permission {
  name: string;
  group: string;
  description: string;
}

export interface ApprovalTicket {
  id: number;
  requester: string;
  requester_role: string;
  action: string;
  doc_id: string | null;
  doc_name: string | null;
  employee_id: string | null;
  employee_name: string | null;
  department: string;
  reason: string;
  status: "pending" | "approved" | "rejected" | "used" | "cancelled";
  expired: boolean;
  decided_by: string | null;
  created_at: string;
  expires_at: string;
}

/** Actions a level can be set to do only after approval from above. */
export const APPROVABLE: [string, string][] = [
  ["doc.upload", "Upload a document"],
  ["doc.view", "Open a document"],
  ["doc.download", "Download a document"],
  ["doc.retype", "Change a document's type"],
  ["doc.search", "Search inside documents"],
];

/** The permission an approvable action needs (searching is part of doc.read). */
export const approvalNeeds = (a: string) => (a === "doc.search" ? "doc.read" : a);

export interface UploadRequest {
  id: number;
  employee_id: string;
  employee_name: string;
  department: string;
  doc_type: string | null;
  note: string;
  requested_by: string;
  status: "open" | "fulfilled" | "cancelled";
  expired: boolean;
  created_at: string;
  expires_at: string;
  doc_id: string | null;
}

export interface DocTypeDef {
  name: string;
  keywords: string[];
}

export const AUDIT_ACTIONS = [
  "login", "login_failed", "upload", "malware_blocked", "view", "download", "search", "view_denied", "download_denied", "retype", "denied",
  "delete_request", "delete_approve", "delete_reject", "purge", "seal", "role_create", "type_create",
  "proofs_run", "tamper_detected", "setup", "user_create", "user_update", "password_reset", "password_change",
  "sign_out_all", "employee_create", "employee_update", "otp_sent", "search_mode", "llm_call", "audit_export", "setting_change", "capture_attempt",
  "analytics_view", "support_ticket", "invite_sent", "reset_requested", "data_request", "data_export", "data_erase",
  "role_update", "role_order", "role_delete", "upload_request", "upload_request_cancel",
  "approval_request", "approval_approve", "approval_reject",
] as const;

/** Result of an access to a file, as the change request asks: allowed or denied. Other actions have none. */
export type AuditOutcome = "allowed" | "denied";

export function auditOutcome(e: { action: string; detail?: string | null }): AuditOutcome | null {
  if (e.action.endsWith("denied") || (e.detail ?? "").toLowerCase().startsWith("denied")) return "denied";
  if (e.action === "view" || e.action === "download") return "allowed";
  return null;
}

// ---------------------------------------------------------------- token + events

const TOKEN_KEY = "vaqard.token";
const DEVICE_KEY = "vaqard.device";

/** Renamed from Kavach (6 Dec 2026): carry this browser's verified-device id and guide progress over, once. */
export function migrateStorage(store: Storage = localStorage): void {
  const old = Array.from({ length: store.length }, (_, i) => store.key(i)).filter((k): k is string => !!k?.startsWith("kavach."));
  for (const key of old) {
    const next = "vaqard." + key.slice("kavach.".length);
    if (store.getItem(next) === null) store.setItem(next, store.getItem(key) ?? "");
    store.removeItem(key);
  }
}
try { migrateStorage(); } catch { /* storage blocked: nothing to carry over */ }

/** Random id for this browser, kept in localStorage: the server skips the emailed code on a browser it has verified. */
export function deviceId(): string {
  let id = localStorage.getItem(DEVICE_KEY);
  if (!id) {
    id = Array.from(crypto.getRandomValues(new Uint8Array(16)), (b) => b.toString(16).padStart(2, "0")).join("");
    localStorage.setItem(DEVICE_KEY, id);
  }
  return id;
}

export type Session = { token: string; user: User };
/** Login or setup answer: a session, or (email_otp) a code was emailed to the masked address. */
export type SignIn = Session | { otp_required: true; challenge: string; email: string } | { totp_required: true; challenge: string };
export type TotpEnrolment = { secret: string; uri: string; qr: string };

export const tokenStore = {
  get: (): string | null => sessionStorage.getItem(TOKEN_KEY),
  set: (t: string) => sessionStorage.setItem(TOKEN_KEY, t),
  clear: () => sessionStorage.removeItem(TOKEN_KEY),
};

export class ApiError extends Error {
  status: number;
  constructor(status: number, message: string) {
    super(message);
    this.status = status;
  }
}

type Listener = (err: ApiError) => void;
const listeners = new Set<Listener>();
/** Subscribe to every API error (used by the app shell for 401 → login, 403 → toast). */
export function onApiError(fn: Listener): () => void {
  listeners.add(fn);
  return () => listeners.delete(fn);
}

/** Pull a readable message out of a FastAPI-style error body. */
export function errorMessage(body: unknown, fallback: string): string {
  if (body && typeof body === "object" && "detail" in body) {
    const d = (body as { detail: unknown }).detail;
    if (typeof d === "string") return d;
    if (Array.isArray(d) && d.length) {
      const first = d[0] as { msg?: string; loc?: unknown[] };
      if (first?.msg) return first.loc ? `${first.loc.slice(1).join(".")}: ${first.msg}` : first.msg;
    }
  }
  return fallback;
}

/** Build a query string, dropping empty values. */
export function qs(params: Record<string, string | number | null | undefined>): string {
  const sp = new URLSearchParams();
  for (const [k, v] of Object.entries(params)) {
    if (v === null || v === undefined || v === "") continue;
    sp.set(k, String(v));
  }
  const s = sp.toString();
  return s ? `?${s}` : "";
}

export async function raw(path: string, init: RequestInit = {}, opts: { silent?: boolean } = {}): Promise<Response> {
  const headers = new Headers(init.headers);
  const token = tokenStore.get();
  if (token) headers.set("Authorization", `Bearer ${token}`);
  if (init.body && typeof init.body === "string") headers.set("Content-Type", "application/json");
  const app = nativePlatform();
  if (app) headers.set("X-Vaqard-Client", app); // the server tells the apps apart by Origin; this splits macOS/Linux
  let res: Response;
  try {
    res = await fetch(`${serverBase()}/api${path}`, { ...init, headers });
  } catch {
    const err = new ApiError(0, "Cannot reach the Vaqard API. Is the server running?");
    if (!opts.silent) listeners.forEach((l) => l(err));
    throw err;
  }
  if (!res.ok) {
    let body: unknown = null;
    try {
      body = await res.json();
    } catch {
      /* not JSON */
    }
    const err = new ApiError(res.status, errorMessage(body, `${res.status} ${res.statusText || "error"}`));
    // 401 always reaches the shell (→ login), except for the sign-in calls themselves.
    if (!opts.silent || (res.status === 401 && !path.startsWith("/auth/"))) listeners.forEach((l) => l(err));
    throw err;
  }
  if (COUNTS_FOR_PROGRESS(init.method ?? "GET", path)) window.dispatchEvent(new Event(PROGRESS_EVENT));
  return res;
}

/** Fired after a request that can tick a guide task or milestone, so the guide refetches /api/me/progress. */
export const PROGRESS_EVENT = "vaqard:progress";
const COUNTS_FOR_PROGRESS = (method: string, path: string) =>
  method !== "GET" ? !path.startsWith("/auth/") : /^\/(audit\/verify\?record|my-access|search|documents\/[^/]+\/(view|download))/.test(path);

export async function json<T>(path: string, init: RequestInit = {}, opts: { silent?: boolean } = {}): Promise<T> {
  const res = await raw(path, init, opts);
  if (res.status === 204) return undefined as T;
  return (await res.json()) as T;
}

export const post = (body?: unknown): RequestInit => ({
  method: "POST",
  body: body === undefined ? undefined : JSON.stringify(body),
});

/** Accept either a bare array or an object wrapping one (e.g. {requests: [...]}) for loosely specified routes. */
export function asList<T>(data: unknown): T[] {
  if (Array.isArray(data)) return data as T[];
  if (data && typeof data === "object") {
    for (const v of Object.values(data)) if (Array.isArray(v)) return v as T[];
  }
  return [];
}

// ---------------------------------------------------------------- endpoints

export const api = {
  health: () => json<unknown>("/health", {}, { silent: true }),
  config: () => json<AppConfig>("/config"),

  login: (username: string, password: string) =>
    json<SignIn>("/auth/login", post({ username, password, device_id: deviceId() }), { silent: true }),
  /** Demo mode only: the server signs in a fictional demo account; the shared password never reaches the browser. */
  demoLogin: (username: string) => json<SignIn>("/auth/demo", post({ username, device_id: deviceId() }), { silent: true }),
  verifyOtp: (challenge: string, code: string) =>
    json<SignIn>("/auth/otp", post({ challenge, code, device_id: deviceId() }), { silent: true }),
  verifyTotp: (challenge: string, code: string) => json<Session>("/auth/totp", post({ challenge, code }), { silent: true }),
  totpStart: () => json<TotpEnrolment>("/me/2fa/start", post(), { silent: true }),
  totpEnable: (code: string) => json<Session & { backup_codes: string[] }>("/me/2fa/enable", post({ code }), { silent: true }),
  totpDisable: (password: string, code: string) => json<Session>("/me/2fa/disable", post({ password, code }), { silent: true }),
  resetTotp: (username: string) => json<Account>(`/users/${encodeURIComponent(username)}/reset-2fa`, post(), { silent: true }),
  resendOtp: (challenge: string) => json<void>("/auth/otp/resend", post({ challenge }), { silent: true }),
  me: () => json<User>("/me", {}, { silent: true }),
  setup: (body: SetupBody) => json<SignIn>("/setup", post({ ...body, device_id: deviceId() }), { silent: true }),
  changePassword: (current_password: string, new_password: string) =>
    json<{ token: string; user: User }>("/me/password", post({ current_password, new_password }), { silent: true }),
  signOutEverywhere: () => json<void>("/me/sign-out-everywhere", post()),

  users: () => json<Account[]>("/users"),
  createUser: (u: Pick<Account, "username" | "name" | "role" | "department" | "employee_id" | "email"> & { temporary_password: string; approvals?: string[] | null }) =>
    json<Account>("/users", post(u), { silent: true }),
  updateUser: (username: string, patch: Partial<Pick<Account, "name" | "role" | "department" | "employee_id" | "email" | "active">> & { approvals?: string[] | null }) =>
    json<Account>(`/users/${encodeURIComponent(username)}`, { method: "PATCH", body: JSON.stringify(patch) }, { silent: true }),
  resetPassword: (username: string, temporary_password: string) =>
    json<Account>(`/users/${encodeURIComponent(username)}/reset-password`, post({ temporary_password }), { silent: true }),
  createEmployee: (e: Employee) => json<Employee>("/employees", post(e), { silent: true }),
  updateEmployee: (id: string, patch: Partial<Pick<Employee, "name" | "department">>) =>
    json<Employee>(`/employees/${encodeURIComponent(id)}`, { method: "PATCH", body: JSON.stringify(patch) }, { silent: true }),
  /** Roles the signed-in manager may give out, lowest first. */
  roleNames: () => json<{ name: string; label: string }[]>("/role-names"),

  documents: () => json<KDocument[]>("/documents"),
  upload: (form: FormData) => json<UploadResult>("/documents", { method: "POST", body: form }),
  retype: (id: string, doc_type: string) =>
    json<KDocument>(`/documents/${id}`, { method: "PATCH", body: JSON.stringify({ doc_type }) }),
  fileBlob: async (id: string, kind: "view" | "download", opts: { silent?: boolean } = {}): Promise<Blob> =>
    (await raw(`/documents/${encodeURIComponent(id)}/${kind}`, {}, opts)).blob(),
  vaultProof: (id: string) => json<VaultProof>(`/documents/${id}/vault-proof`),

  search: (q: string) => json<SearchResponse>(`/search${qs({ q })}`),
  employees: () => json<Employee[]>("/employees"),

  audit: (limit: number, offset: number, action: string, outcome: AuditOutcome | "" = "") =>
    json<AuditPage>(`/audit${qs({ limit, offset, action, outcome })}`),
  auditVerify: (record = false) => json<AuditVerify>(record ? "/audit/verify?record=true" : "/audit/verify"),
  myProgress: () => json<Progress>("/me/progress", {}, { silent: true }),
  auditSeal: () => json<unknown>("/audit/seal", post()),
  /** Single-file kit sealed with the admin's passphrase (POST, so it never sits in a URL), or the split kit. */
  recoveryKey: async (kit: { passphrase: string } | { shares: number; threshold: number }): Promise<Blob> =>
    ("passphrase" in kit
      ? await raw("/recovery-key", post(kit), { silent: true })
      : await raw(`/recovery-key${qs(kit)}`, {}, { silent: true })).blob(),

  alerts: (all = false) => json<{ alerts: InsiderAlert[]; rules: Record<string, string> }>(`/alerts${all ? "?all=true" : ""}`),
  ackAlert: (id: number, note: string) => json<InsiderAlert>(`/alerts/${id}/ack`, post({ note }), { silent: true }),
  decoys: () => json<Decoy[]>("/decoys"),
  markDecoy: (doc_id: string) => json<unknown>("/decoys", post({ doc_id }), { silent: true }),
  unmarkDecoy: (doc_id: string) => json<unknown>(`/decoys/${encodeURIComponent(doc_id)}`, { method: "DELETE" }, { silent: true }),

  incidents: () => json<Incident[]>("/incidents"),
  openIncident: (body: { title: string; discovered_at: string; started_at: string; ended_at?: string; description: string; suspects: string[]; contact: string }) =>
    json<Incident>("/incidents", post(body), { silent: true }),
  updateIncident: (id: number, body: Partial<Pick<Incident, "status" | "mitigation" | "description" | "contact">> & { findings?: string; remedial?: string }) =>
    json<Incident>(`/incidents/${id}`, { method: "PATCH", body: JSON.stringify(body) }, { silent: true }),
  incidentReport: async (id: number): Promise<Blob> => (await raw(`/incidents/${id}/report.docx`, {}, { silent: true })).blob(),

  traceFile: (file: File) => {
    const fd = new FormData();
    fd.append("file", file);
    return json<TraceResult>("/leaks/trace", { method: "POST", body: fd }, { silent: true });
  },
  traceCode: (code: string) => json<TraceResult>(`/leaks/trace${qs({ code })}`, {}, { silent: true }),
  confirmRecoveryKey: (last_chars: string) =>
    json<{ confirmed: boolean }>("/recovery-key/confirm", post({ last_chars }), { silent: true }),
  setProtectedViewing: (mode: ProtectedViewing) =>
    json<{ protected_viewing: ProtectedViewing }>("/settings/protected-viewing", post({ mode })),
  /** Fire-and-forget audit of a capture attempt (screen_protect). Never shows an error. */
  reportCapture: (kind: CaptureKind, doc_id: string | null, detail = "") =>
    raw("/capture-events", post({ kind, doc_id, detail: detail.slice(0, 80) }), { silent: true }).catch(() => undefined),
  auditExport: async (action: string, outcome: AuditOutcome | ""): Promise<Blob> =>
    (await raw(`/audit/export.xlsx${qs({ action, outcome })}`)).blob(),
  searchStatus: () => json<SearchStatus>("/search/status", {}, { silent: true }),
  setSearchMode: (mode: SearchMode) => json<SearchStatus>("/search/mode", post({ mode })),

  deleteRequest: (id: string, reason: string) => json<unknown>(`/documents/${id}/delete-request`, post({ reason })),
  deletions: async () => asList<DeletionRequest>(await json<unknown>("/deletions")),
  // silent: the page shows the API's message inline (e.g. "cannot approve your own request")
  approveDeletion: (id: number) => json<unknown>(`/deletions/${id}/approve`, post(), { silent: true }),
  rejectDeletion: (id: number) => json<unknown>(`/deletions/${id}/reject`, post(), { silent: true }),

  runProofs: () => json<ProofRun>("/proofs/run", post()),
  myAccess: () => json<{ entries: AccessEntry[]; documents: number }>("/my-access"),

  purge: () => json<{ purged: number }>("/retention/purge", post()),

  roles: async () => asList<Role>(await json<unknown>("/roles")),
  permissions: () => json<Permission[]>("/permissions"),
  createRole: (r: Role & { below?: string }) => json<Role>("/roles", post(r), { silent: true }),
  updateRole: (name: string, patch: Partial<Pick<Role, "label" | "search_scope" | "permissions" | "description" | "approvals">>) =>
    json<Role>(`/roles/${encodeURIComponent(name)}`, { method: "PATCH", body: JSON.stringify(patch) }, { silent: true }),
  orderRoles: (names: string[]) => json<Role[]>("/roles/order", post({ names }), { silent: true }),
  deleteRole: (name: string) => json<void>(`/roles/${encodeURIComponent(name)}`, { method: "DELETE" }, { silent: true }),

  approvals: () => json<{ mine: ApprovalTicket[]; to_decide: ApprovalTicket[]; rules: string[] }>("/approvals"),
  askApproval: (b: { action: string; doc_id?: string; employee_id?: string; reason: string }) =>
    json<ApprovalTicket>("/approvals", post(b), { silent: true }),
  decideApproval: (id: number, approve: boolean) =>
    json<ApprovalTicket>(`/approvals/${id}/${approve ? "approve" : "reject"}`, post(), { silent: true }),

  uploadRequests: () => json<UploadRequest[]>("/upload-requests"),
  createUploadRequest: (r: { employee_id: string; doc_type?: string | null; note?: string; days?: number }) =>
    json<UploadRequest>("/upload-requests", post(r), { silent: true }),
  cancelUploadRequest: (id: number) => json<UploadRequest>(`/upload-requests/${id}/cancel`, post(), { silent: true }),
  docTypes: async () => asList<DocTypeDef>(await json<unknown>("/doc-types")),
  createDocType: (t: DocTypeDef) => json<DocTypeDef>("/doc-types", post(t)),
};
