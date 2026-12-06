import { useCallback, useEffect, useState } from "react";
import { BellRing, Check, RefreshCw, Trash2 } from "lucide-react";
import { ApiError, api, type Decoy, type InsiderAlert, type KDocument } from "../api";
import { PageHeader } from "../components/Layout";
import { useToast } from "../components/Toast";
import { formatDate } from "../format";
import { SkeletonRows } from "../components/Skeleton";

const RULE: Record<string, string> = {
  decoy_opened: "Opened a decoy file",
  decoy_in_search: "Decoy file in search results",
  bulk_access: "Many files in a short time",
  denied_burst: "Many refusals in a short time",
  after_hours: "File access outside office hours",
  salary_sweep: "Pay files of many employees",
};
const SEV: Record<string, string> = { high: "badge-bad", medium: "badge-warn", low: "badge-muted" };

/** Admin: insider alerts (decoys + behaviour rules over the audit log) and the decoy list. */
export function Alerts() {
  const toast = useToast();
  const [items, setItems] = useState<InsiderAlert[] | null>(null);
  const [rules, setRules] = useState<Record<string, string>>({});
  const [showAll, setShowAll] = useState(false);
  const [decoys, setDecoys] = useState<Decoy[]>([]);
  const [docs, setDocs] = useState<KDocument[]>([]);
  const [pick, setPick] = useState("");
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      const [a, d, all] = await Promise.all([api.alerts(showAll), api.decoys(), api.documents()]);
      setItems(a.alerts);
      setRules(a.rules);
      setDecoys(d);
      setDocs(all);
    } catch {
      setItems((x) => x ?? []);
    }
  }, [showAll]);

  useEffect(() => {
    void load();
  }, [load]);

  const fail = (err: unknown) => setError(err instanceof ApiError ? err.message : "Something went wrong");

  const ack = async (a: InsiderAlert) => {
    const note = window.prompt("What did you find? (optional, saved in the audit log)") ?? "";
    try {
      await api.ackAlert(a.id, note);
      toast.success("Alert closed");
      void load();
    } catch (err) {
      fail(err);
    }
  };

  const mark = async () => {
    if (!pick) return;
    try {
      await api.markDecoy(pick);
      setPick("");
      toast.success("Marked as decoy. Any open of this file now raises a high alert.");
      void load();
    } catch (err) {
      fail(err);
    }
  };

  const unmark = async (d: Decoy) => {
    try {
      await api.unmarkDecoy(d.doc_id);
      void load();
    } catch (err) {
      fail(err);
    }
  };

  const decoyIds = new Set(decoys.map((d) => d.doc_id));
  return (
    <>
      <PageHeader
        title="Alerts and decoys"
        subtitle="Kavach watches the audit log for misuse: decoy files, bulk downloads, refusal bursts, after-hours access and pay-file sweeps."
        actions={<button className="btn btn-ghost" onClick={load} aria-label="Refresh"><RefreshCw size={16} /></button>}
      />
      <div className="stack">
      {error && <div className="callout callout-bad" role="alert">{error}</div>}
      <div className="card">
        <div className="row-between">
          <h3>{showAll ? "All alerts" : "Open alerts"}</h3>
          <label className="check"><input type="checkbox" checked={showAll} onChange={(e) => setShowAll(e.target.checked)} /> <span>Show closed</span></label>
        </div>
        {items === null ? (
          <SkeletonRows label="Loading alerts" />
        ) : items.length === 0 ? (
          <div className="empty"><BellRing size={34} /><p>No alerts. Kavach is watching.</p></div>
        ) : (
          <div className="table-wrap">
            <table className="table">
              <thead><tr><th>When</th><th>Severity</th><th>What</th><th>Account</th><th>File</th><th>Detail</th><th className="right" /></tr></thead>
              <tbody>
                {items.map((a) => (
                  <tr key={a.id}>
                    <td className="nowrap">{formatDate(a.ts, true)}</td>
                    <td><span className={`badge ${SEV[a.severity]}`}>{a.severity}</span></td>
                    <td className="strong">{RULE[a.rule] ?? a.rule}</td>
                    <td>{a.username}</td>
                    <td>{a.doc_name ?? "—"}</td>
                    <td>{a.detail}{a.acked_by && <div className="muted">Closed by {a.acked_by}{a.note ? `: ${a.note}` : ""}</div>}</td>
                    <td className="right">
                      {!a.acked_at && <button className="btn btn-sm" onClick={() => void ack(a)}><Check size={15} /> Close</button>}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        <p className="muted small" style={{ marginTop: 12 }}>
          Rules: {rules.bulk}; {rules.denied}; {rules.sweep}; office hours {rules.office_hours}. Admins with an email get each alert by email, without file names.
        </p>
      </div>

      <div className="card stack">
        <h3>Decoy files</h3>
        <p className="muted">
          Upload a believable fake (for example "Salary revisions FY27.pdf") for a placeholder employee, then mark it here.
          Nobody has a reason to open it, so any view or download raises a high alert. Only admins can see which files are decoys.
        </p>
        <div className="row">
          <select className="input" value={pick} onChange={(e) => setPick(e.target.value)} aria-label="Document to mark as decoy">
            <option value="">Choose a document…</option>
            {docs.filter((d) => !decoyIds.has(d.id)).map((d) => <option key={d.id} value={d.id}>{d.filename}</option>)}
          </select>
          <button className="btn btn-primary" disabled={!pick} onClick={() => void mark()}>Mark as decoy</button>
        </div>
        {decoys.length > 0 && (
          <div className="table-wrap">
            <table className="table">
              <thead><tr><th>File</th><th>Marked by</th><th>When</th><th className="right" /></tr></thead>
              <tbody>
                {decoys.map((d) => (
                  <tr key={d.doc_id}>
                    <td className="strong">{d.filename}</td>
                    <td>{d.marked_by}</td>
                    <td className="nowrap">{formatDate(d.marked_at, true)}</td>
                    <td className="right"><button className="btn btn-sm" onClick={() => void unmark(d)}><Trash2 size={15} /> Unmark</button></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
      </div>
    </>
  );
}
