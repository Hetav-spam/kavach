import { useCallback, useEffect, useState, type FormEvent } from "react";
import { Check, Send, X } from "lucide-react";
import { api, ApiError, APPROVABLE, type ApprovalTicket, type Employee, type KDocument } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { useToast } from "../components/Toast";
import { formatDate } from "../format";

const actionLabel = (a: string) => APPROVABLE.find(([k]) => k === a)?.[1] ?? a;

function state(t: ApprovalTicket): string {
  if (t.expired) return "Expired";
  return { pending: "Waiting", approved: `Approved by ${t.decided_by}, use by ${formatDate(t.expires_at)}`,
    rejected: `Rejected by ${t.decided_by}`, used: "Used", cancelled: "Cancelled" }[t.status];
}

const target = (t: ApprovalTicket) => t.doc_name ?? (t.employee_name ? `for ${t.employee_name}` : t.doc_id ?? t.employee_id ?? "");

/** Approval tickets: levels with approval rules ask here; someone higher who holds the action decides. */
export function Approvals() {
  const { user } = useAuth();
  const toast = useToast();
  const rules = user?.approvals ?? [];
  const params = new URLSearchParams(location.hash.split("?")[1] ?? "");
  const [data, setData] = useState<{ mine: ApprovalTicket[]; to_decide: ApprovalTicket[] } | null>(null);
  const [docs, setDocs] = useState<KDocument[]>([]);
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [f, setF] = useState({ action: params.get("action") ?? rules[0] ?? "", doc_id: params.get("doc") ?? "",
    employee_id: params.get("employee") ?? "", reason: "" });
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const load = useCallback(async () => {
    try {
      setData(await api.approvals());
    } catch {
      setData((d) => d ?? { mine: [], to_decide: [] });
    }
  }, []);
  useEffect(() => {
    void load();
    if (rules.some((r) => r !== "doc.upload" && r !== "doc.search")) api.documents().then(setDocs, () => setDocs([]));
    if (rules.includes("doc.upload")) api.employees().then(setEmployees, () => setEmployees([]));
  }, [load]); // eslint-disable-line react-hooks/exhaustive-deps

  const ask = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const t = f.action === "doc.search" ? {} : f.action === "doc.upload" ? { employee_id: f.employee_id } : { doc_id: f.doc_id };
      await api.askApproval({ action: f.action, reason: f.reason, ...t });
      toast.success("Request sent. You can go ahead once someone above you approves it.");
      setF({ ...f, reason: "" });
      await load();
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not send the request.");
    } finally {
      setBusy(false);
    }
  };

  const decide = async (t: ApprovalTicket, ok: boolean) => {
    setError(null);
    try {
      await api.decideApproval(t.id, ok);
      toast.success(`${ok ? "Approved" : "Rejected"}: ${actionLabel(t.action)} by ${t.requester}`);
      await load();
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not decide.");
    }
  };

  return (
    <>
      <PageHeader title="Approvals"
        subtitle="Some levels need approval from someone higher before certain actions. Each approval allows that one action once, within 7 days, and every step is audited." />
      {error && <div className="callout callout-bad" role="alert">{error}</div>}

      {data && data.to_decide.length > 0 && (
        <div className="card">
          <h3>Waiting for you</h3>
          <ul className="proof-list">
            {data.to_decide.map((t) => (
              <li key={t.id} className="proof-item">
                <div className="proof-head">
                  <span>
                    <strong>{t.requester}</strong> <span className="muted small">{t.requester_role} · {t.department}</span>
                    <div>{actionLabel(t.action)}: {target(t)}</div>
                    <div className="muted small">“{t.reason}” · {formatDate(t.created_at)}</div>
                  </span>
                  <span className="nowrap">
                    <button className="btn btn-sm btn-primary" onClick={() => void decide(t, true)}><Check size={14} /> Approve</button>{" "}
                    <button className="btn btn-sm btn-ghost" onClick={() => void decide(t, false)}><X size={14} /> Reject</button>
                  </span>
                </div>
              </li>
            ))}
          </ul>
        </div>
      )}

      {rules.length > 0 && (
        <div className="grid-2">
          <form className="card stack" onSubmit={ask}>
            <div>
              <h3>Ask for approval</h3>
              <p className="muted small">Your level needs approval for: {rules.map(actionLabel).join(", ")}.</p>
            </div>
            <label className="field"><span>Action</span>
              <select className="input" value={f.action} onChange={(e) => setF({ ...f, action: e.target.value })}>
                {rules.map((r) => <option key={r} value={r}>{actionLabel(r)}</option>)}
              </select>
            </label>
            {f.action === "doc.search" ? (
              <p className="muted small">One approval covers one search. Say what you are looking for in the reason.</p>
            ) : f.action === "doc.upload" ? (
              <label className="field"><span>Whose record</span>
                <select className="input" value={f.employee_id} onChange={(e) => setF({ ...f, employee_id: e.target.value })} required>
                  <option value="">Select employee…</option>
                  {employees.map((e) => <option key={e.employee_id} value={e.employee_id}>{e.name} · {e.employee_id} · {e.department}</option>)}
                </select>
              </label>
            ) : (
              <label className="field"><span>Document</span>
                <select className="input" value={f.doc_id} onChange={(e) => setF({ ...f, doc_id: e.target.value })} required>
                  <option value="">Select document…</option>
                  {docs.map((d) => <option key={d.id} value={d.id}>{d.filename} · {d.owner_name ?? d.owner_employee_id}</option>)}
                </select>
              </label>
            )}
            <label className="field"><span>Reason</span>
              <input className="input" value={f.reason} onChange={(e) => setF({ ...f, reason: e.target.value })} required minLength={3} maxLength={300} placeholder="e.g. October payslip from payroll" />
            </label>
            <button className="btn btn-primary" disabled={busy}><Send size={16} /> Send request</button>
          </form>

          <div className="card">
            <h3>Your requests</h3>
            {data && data.mine.length === 0 && <p className="muted small">None yet.</p>}
            <ul className="proof-list">
              {(data?.mine ?? []).map((t) => (
                <li key={t.id} className="proof-item">
                  <div>
                    <strong>{actionLabel(t.action)}</strong> <span className="muted small">{target(t)}</span>
                    <div className="muted small">{state(t)}</div>
                  </div>
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}

      {data && rules.length === 0 && data.to_decide.length === 0 && (
        <div className="card empty"><h3>Nothing waiting</h3><p className="small">Requests from levels below you that need your approval appear here.</p></div>
      )}
    </>
  );
}
