import { useCallback, useEffect, useState } from "react";
import { ChevronLeft, ChevronRight, FileSpreadsheet, Link2, Lock, RefreshCw, ShieldAlert, ShieldCheck, Stamp, XCircle } from "lucide-react";
import { AUDIT_ACTIONS, api, auditOutcome, type AuditOutcome, type AuditPage, type AuditVerify } from "../api";
import { PageHeader } from "../components/Layout";
import { ActionBadge, OutcomeBadge } from "../components/Badges";
import { useToast } from "../components/Toast";
import { formatDate, shortHash } from "../format";
import { SkeletonRows } from "../components/Skeleton";
import { saveBlob } from "../components/download";

const LIMIT = 50;

export function Audit() {
  const toast = useToast();
  const [page, setPage] = useState<AuditPage | null>(null);
  const [offset, setOffset] = useState(0);
  const [action, setAction] = useState("");
  const [outcome, setOutcome] = useState<AuditOutcome | "">("");
  const [verify, setVerify] = useState<AuditVerify | null>(null);
  const [verifying, setVerifying] = useState(false);
  const [sealing, setSealing] = useState(false);
  const [exporting, setExporting] = useState(false);

  const exportExcel = async () => {
    setExporting(true);
    try {
      const blob = await api.auditExport(action, outcome);
      const day = new Date().toISOString().slice(0, 10);
      saveBlob(blob, `vaqard-audit-${day}${outcome ? `-${outcome}` : ""}${action ? `-${action}` : ""}.xlsx`);
      toast.success("Audit log exported to Excel. The export itself is recorded in the log.");
      void load();
    } catch {
      /* toast shown */
    } finally {
      setExporting(false);
    }
  };

  const load = useCallback(async () => {
    try {
      setPage(await api.audit(LIMIT, offset, action, outcome));
    } catch {
      setPage((p) => p ?? { total: 0, entries: [] });
    }
  }, [offset, action, outcome]);

  useEffect(() => {
    void load();
  }, [load]);

  const runVerify = async () => {
    setVerifying(true);
    try {
      setVerify(await api.auditVerify(true));
    } catch {
      /* toast */
    } finally {
      setVerifying(false);
    }
  };

  const seal = async () => {
    setSealing(true);
    try {
      await api.auditSeal();
      toast.success("Checkpoint sealed with ML-DSA-65");
      await Promise.all([runVerify(), load()]);
    } catch {
      /* toast */
    } finally {
      setSealing(false);
    }
  };

  const total = page?.total ?? 0;
  const from = total === 0 ? 0 : offset + 1;
  const to = Math.min(offset + LIMIT, total);

  return (
    <>
      <PageHeader title="Audit log" subtitle="One row per access: who, which file, when, allowed or denied. Hash-chained and signed." />

      <div className="card integrity">
        <div className="integrity-main">
          <div>
            <div className="label">Chain integrity</div>
            {!verify ? (
              <p className="muted">Recompute every SHA3-256 link and check the post-quantum signed checkpoints.</p>
            ) : verify.ok ? (
              <div className="verdict verdict-ok">
                <ShieldCheck size={22} /> Chain intact: {verify.checked} entries, {verify.hash_alg}
              </div>
            ) : (
              <div className="verdict verdict-bad">
                <ShieldAlert size={22} /> Broken at #{verify.broken_at} ({verify.checked} entries checked)
              </div>
            )}
          </div>
          <div className="row-actions">
            <button className="btn btn-primary" onClick={runVerify} disabled={verifying}>
              <Link2 size={16} /> {verifying ? "Verifying…" : "Verify chain"}
            </button>
            <button className="btn" onClick={seal} disabled={sealing}>
              <Stamp size={16} /> {sealing ? "Sealing…" : "Seal now"}
            </button>
          </div>
        </div>

        {verify && (
          <div className="checkpoints">
            <div className="label">Signed checkpoints</div>
            {verify.checkpoints.length === 0 ? (
              <p className="muted small">No checkpoints yet. Use “Seal now” to sign the current chain head.</p>
            ) : (
              <ul>
                {verify.checkpoints.map((c) => (
                  <li key={c.id}>
                    {c.valid ? <ShieldCheck size={16} className="ok-text" /> : <XCircle size={16} className="bad-text" />}
                    <span>Checkpoint #{c.id} · up to entry #{c.upto_id}</span>
                    <span className="muted small">{formatDate(c.ts, true)}</span>
                    <span className={`badge ${c.valid ? "act-ok" : "act-bad"}`}>{c.signature_alg} {c.valid ? "valid" : "invalid"}</span>
                  </li>
                ))}
              </ul>
            )}
          </div>
        )}
        <p className="note"><Lock size={13} /> Read-only: the database rejects UPDATE and DELETE on this log.</p>
      </div>

      <div className="card">
        <div className="toolbar">
          <select className="input input-auto" value={action} onChange={(e) => { setOffset(0); setAction(e.target.value); }}>
            <option value="">All actions</option>
            {AUDIT_ACTIONS.map((a) => <option key={a} value={a}>{a}</option>)}
          </select>
          <select className="input input-auto" aria-label="Filter by outcome" value={outcome}
            onChange={(e) => { setOffset(0); setOutcome(e.target.value as AuditOutcome | ""); }}>
            <option value="">All outcomes</option>
            <option value="allowed">Allowed file access</option>
            <option value="denied">Denied attempts</option>
          </select>
          <span className="muted small grow">{from}–{to} of {total}</span>
          <button className="btn btn-sm" onClick={exportExcel} disabled={exporting || total === 0}
            title="Download the entries matching these filters as an Excel file">
            <FileSpreadsheet size={15} /> {exporting ? "Exporting…" : "Export to Excel"}
          </button>
          <button className="btn btn-ghost" onClick={load} title="Refresh"><RefreshCw size={16} /></button>
          <button className="btn btn-sm" disabled={offset === 0} onClick={() => setOffset(Math.max(0, offset - LIMIT))}>
            <ChevronLeft size={15} /> Newer
          </button>
          <button className="btn btn-sm" disabled={offset + LIMIT >= total} onClick={() => setOffset(offset + LIMIT)}>
            Older <ChevronRight size={15} />
          </button>
        </div>
        {page === null ? (
          <SkeletonRows label="Loading audit log" />
        ) : page.entries.length === 0 ? (
          <div className="empty"><p>No audit entries{action && ` for "${action}"`}{outcome && ` (${outcome})`}.</p></div>
        ) : (
          <div className="table-wrap">
            <table className="table table-compact">
              <thead>
                <tr>
                  <th>#</th>
                  <th>When</th>
                  <th>Who</th>
                  <th>Role</th>
                  <th>Action</th>
                  <th>File</th>
                  <th>Outcome</th>
                  <th>Detail</th>
                  <th>Hash</th>
                </tr>
              </thead>
              <tbody>
                {page.entries.map((e) => (
                  <tr key={e.id} className={auditOutcome(e) === "denied" ? "row-denied" : undefined}>
                    <td className="mono muted">{e.id}</td>
                    <td className="nowrap">{formatDate(e.ts, true)}</td>
                    <td>{e.username ?? "–"}</td>
                    <td>{e.role ?? "–"}</td>
                    <td><ActionBadge action={e.action} /></td>
                    <td className="truncate" title={e.doc_name ?? e.doc_id ?? ""}>{e.doc_name ?? (e.doc_id ? `link #${e.doc_id}` : "–")}</td>
                    <td><OutcomeBadge outcome={auditOutcome(e)} /></td>
                    <td className="truncate detail" title={e.detail ?? ""}>{e.detail || "–"}</td>
                    <td className="mono small" title={`hash ${e.hash}\nprev ${e.prev_hash}`}>{shortHash(e.hash)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </>
  );
}
