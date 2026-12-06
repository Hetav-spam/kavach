import { ScanLine, FileText } from "lucide-react";
import { sourceLabel } from "../format";

export function RoleBadge({ role }: { role: string }) {
  return <span className={`badge role-${role.toLowerCase().replace(/[^a-z0-9]+/g, "-")}`}>{role}</span>;
}

export function TypeBadge({ type, source }: { type: string; source?: string }) {
  return (
    <span className="type-badge">
      <span className="badge badge-type">{type}</span>
      {source && <span className={`source-hint src-${source}`} title={`classified by: ${source}`}>{sourceLabel(source)}</span>}
    </span>
  );
}

export function ScanBadge({ isScan }: { isScan: boolean }) {
  return isScan ? (
    <span className="badge badge-scan" title="Scanned image, text extracted with OCR">
      <ScanLine size={12} /> Scan · OCR
    </span>
  ) : (
    <span className="badge badge-muted" title="Digital text">
      <FileText size={12} /> Digital
    </span>
  );
}

const ACTION_GROUP: Record<string, string> = {
  login: "info",
  upload: "ok",
  view: "neutral",
  download: "neutral",
  search: "neutral",
  retype: "warn",
  seal: "ok",
  role_create: "warn",
  type_create: "warn",
  login_failed: "bad",
  denied: "bad",
  view_denied: "bad",
  download_denied: "bad",
  delete_request: "warn",
  delete_approve: "bad",
  delete_reject: "info",
  purge: "bad",
};

export function OutcomeBadge({ outcome }: { outcome: "allowed" | "denied" | null }) {
  if (!outcome) return <span className="muted">–</span>;
  return <span className={`badge outcome act-${outcome === "allowed" ? "ok" : "bad"}`}>{outcome === "allowed" ? "Allowed" : "Denied"}</span>;
}

export function ActionBadge({ action }: { action: string }) {
  return <span className={`badge act-${ACTION_GROUP[action] ?? "neutral"}`}>{action}</span>;
}
