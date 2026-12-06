import { useCallback, useEffect, useState, type FormEvent } from "react";
import { Send, X } from "lucide-react";
import { api, ApiError, type Employee, type UploadRequest } from "../api";
import { useAuth } from "../auth";
import { useToast } from "./Toast";
import { formatDate } from "../format";

export function requestState(r: UploadRequest): string {
  if (r.status === "open") return r.expired ? "Expired" : `Open until ${formatDate(r.expires_at)}`;
  return r.status === "fulfilled" ? "Uploaded" : "Cancelled";
}

/** HR side: ask one employee to upload a document. Employees can upload only against an open request. */
export function UploadRequests() {
  const { config } = useAuth();
  const toast = useToast();
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [items, setItems] = useState<UploadRequest[] | null>(null);
  const [f, setF] = useState({ employee_id: "", doc_type: "", note: "", days: 7 });
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const load = useCallback(async () => {
    try {
      setItems(await api.uploadRequests());
    } catch {
      setItems((x) => x ?? []);
    }
  }, []);
  useEffect(() => {
    void load();
    api.employees().then(setEmployees, () => setEmployees([]));
  }, [load]);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const r = await api.createUploadRequest({ ...f, doc_type: f.doc_type || null });
      toast.success(`Asked ${r.employee_name} to upload${r.doc_type ? ` a ${r.doc_type}` : " a document"}`);
      setF({ ...f, employee_id: "", note: "" });
      await load();
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not send the request.");
    } finally {
      setBusy(false);
    }
  };

  const cancel = async (r: UploadRequest) => {
    try {
      await api.cancelUploadRequest(r.id);
      toast.success(`Request to ${r.employee_name} cancelled`);
      await load();
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not cancel.");
    }
  };

  return (
    <div className="grid-2">
      <form className="card stack" onSubmit={submit}>
        <div>
          <h3>Ask an employee for a document</h3>
          <p className="muted small">They can upload once, to their own record, until the request expires. Every step is in the audit log.</p>
        </div>
        <label className="field"><span>Employee</span>
          <select className="input" value={f.employee_id} onChange={(e) => setF({ ...f, employee_id: e.target.value })} required>
            <option value="">Select employee…</option>
            {employees.map((e) => <option key={e.employee_id} value={e.employee_id}>{e.name} · {e.employee_id} · {e.department}</option>)}
          </select>
        </label>
        <div className="grid-2">
          <label className="field"><span>Document</span>
            <select className="input" value={f.doc_type} onChange={(e) => setF({ ...f, doc_type: e.target.value })}>
              <option value="">Any document</option>
              {config?.doc_types.map((t) => <option key={t} value={t}>{t}</option>)}
            </select>
          </label>
          <label className="field"><span>Open for (days)</span>
            <input className="input" type="number" min={1} max={30} value={f.days} onChange={(e) => setF({ ...f, days: Number(e.target.value) || 7 })} />
          </label>
        </div>
        <label className="field"><span>Note to the employee (optional)</span>
          <input className="input" value={f.note} maxLength={300} onChange={(e) => setF({ ...f, note: e.target.value })} placeholder="e.g. Updated bank proof for payroll" />
        </label>
        {error && <div className="callout callout-bad" role="alert">{error}</div>}
        <button className="btn btn-primary" disabled={busy || !f.employee_id}><Send size={16} /> Send request</button>
      </form>

      <div className="card">
        <h3>Upload requests</h3>
        {items && items.length === 0 && <p className="muted small">No requests yet.</p>}
        <ul className="proof-list">
          {(items ?? []).map((r) => (
            <li key={r.id} className="proof-item">
              <div className="proof-head">
                <span>
                  <strong>{r.employee_name}</strong> <span className="muted small mono">{r.employee_id}</span>
                  <div className="muted small">{r.doc_type ?? "Any document"} · {requestState(r)} · by {r.requested_by}</div>
                  {r.note && <div className="small">{r.note}</div>}
                </span>
                {r.status === "open" && !r.expired && (
                  <button className="btn btn-sm btn-ghost" onClick={() => void cancel(r)}><X size={14} /> Cancel</button>
                )}
              </div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
