import { Fragment, useCallback, useEffect, useMemo, useState } from "react";
import { Download, Eye, FileStack, Stamp, HardDrive, Pencil, RefreshCw, Timer, Trash2, Upload } from "lucide-react";
import { api, tierOf, type KDocument } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { BrandCard } from "../components/BrandCard";
import { useProgress } from "../components/Progress";
import { SetupChecklist } from "../components/ProgressViews";
import { updateGuide, useGuide } from "../guide";
import { ScanBadge, TypeBadge } from "../components/Badges";
import { DocumentViewer } from "../components/DocumentViewer";
import { CopyLinkButton } from "../components/CopyLink";
import { VaultProofModal } from "../components/VaultProof";
import { Modal } from "../components/Modal";
import { downloadDocument } from "../components/download";
import { useToast } from "../components/Toast";
import { filenameParts, formatDate } from "../format";
import { SkeletonRows } from "../components/Skeleton";

export function Documents() {
  const { can, config, user } = useAuth();
  const toast = useToast();
  const [docs, setDocs] = useState<KDocument[] | null>(null);
  const [filter, setFilter] = useState("");
  const [viewing, setViewing] = useState<KDocument | null>(null);
  const [proofOf, setProofOf] = useState<KDocument | null>(null);
  const [retyping, setRetyping] = useState<string | null>(null);
  const [deleting, setDeleting] = useState<KDocument | null>(null);
  const [reason, setReason] = useState("");
  const [busy, setBusy] = useState(false);

  const f = config?.features;
  const { progress } = useProgress();
  const guide = useGuide(user?.username);
  const isEmployee = tierOf(user) === "employee";
  const canRetype = can("doc.retype");
  const canProof = can("audit.read");
  const canDelete = !!f?.two_person_delete && can("doc.delete");
  const canView = can("doc.view");
  const canDownload = can("doc.download");

  const load = useCallback(async () => {
    try {
      setDocs(await api.documents());
    } catch {
      setDocs((d) => d ?? []);
    }
  }, []);

  useEffect(() => {
    void load();
  }, [load]);

  const shown = useMemo(() => {
    const q = filter.trim().toLowerCase();
    if (!docs || !q) return docs ?? [];
    return docs.filter((d) =>
      [d.filename, d.doc_type, d.owner_name, d.owner_employee_id, d.department].some((v) => v?.toLowerCase().includes(q)),
    );
  }, [docs, filter]);

  const retype = async (doc: KDocument, docType: string) => {
    setRetyping(null);
    if (docType === doc.doc_type) return;
    try {
      const updated = await api.retype(doc.id, docType);
      setDocs((ds) => ds?.map((d) => (d.id === doc.id ? { ...d, ...updated, doc_type: docType, type_source: updated?.type_source ?? "manual" } : d)) ?? null);
      toast.success(`${doc.filename} is now "${docType}"`);
    } catch {
      /* toast shown */
    }
  };

  const download = async (doc: KDocument) => {
    try {
      await downloadDocument(doc);
    } catch {
      /* toast shown */
    }
  };

  const purge = async () => {
    if (!confirm("Permanently purge every document past its retention date?")) return;
    try {
      const r = await api.purge();
      toast.success(`Retention purge complete: ${r.purged} document${r.purged === 1 ? "" : "s"} removed`);
      void load();
    } catch {
      /* toast shown */
    }
  };

  const submitDelete = async () => {
    if (!deleting || !reason.trim()) return;
    setBusy(true);
    try {
      await api.deleteRequest(deleting.id, reason.trim());
      toast.success("Delete requested. A second admin must approve it.");
      setDeleting(null);
      setReason("");
      void load();
    } catch {
      /* toast shown */
    } finally {
      setBusy(false);
    }
  };

  const count = docs ? `${docs.length} document${docs.length === 1 ? "" : "s"} you are allowed to open` : "Loading…";

  return (
    <>
      {isEmployee ? (
        <>
          <PageHeader title="My documents" subtitle={count} />
          <div style={{ marginBottom: 20 }}>
            <BrandCard compact heading="h2" eyebrow="Your files" title="How your files are protected"
              text="Each file is encrypted before it is stored. Only you, HR for your department and admins can open it, and every view is logged." />
          </div>
        </>
      ) : (
        <div style={{ marginBottom: 20 }}>
          <BrandCard
            eyebrow={user?.search_scope === "all" ? "All departments" : `${user?.department ?? ""} vault`}
            title="Documents"
            text={count}
            actions={
              <>
                {f?.retention && can("admin.manage") && (
                  <button className="btn btn-outline-brand" onClick={purge}>
                    <Timer size={16} /> Run retention purge now
                  </button>
                )}
                {can("doc.upload") && (
                  <a className="btn btn-on-brand" href="#/upload" data-tour="btn-upload">
                    <Upload size={16} /> Upload
                  </a>
                )}
              </>
            }
          />
        </div>
      )}

      {progress && progress.done < progress.total && !guide.checklistHidden && user && (
        <div style={{ marginBottom: 20 }}>
          <SetupChecklist progress={progress} compact onHide={() => updateGuide(user.username, { checklistHidden: true })} />
        </div>
      )}

      <div className="card">
        <div className="toolbar">
          <input className="input" placeholder="Filter by name, type, owner…" value={filter} onChange={(e) => setFilter(e.target.value)} />
          <button className="btn btn-ghost" onClick={load} title="Refresh">
            <RefreshCw size={16} />
          </button>
        </div>

        {docs === null ? (
          <SkeletonRows label="Loading documents" />
        ) : shown.length === 0 ? (
          <div className="empty">
            <FileStack size={36} />
            <p>{docs.length === 0 ? "No documents yet." : "Nothing matches that filter."}</p>
          </div>
        ) : (
          <div className="table-wrap">
            <table className="table">
              <thead>
                <tr>
                  <th>File</th>
                  <th>Type</th>
                  <th>Owner</th>
                  <th>Department</th>
                  <th>Scan</th>
                  <th>Uploaded</th>
                  {f?.retention && <th>Expires</th>}
                  <th className="right">Actions</th>
                </tr>
              </thead>
              <tbody>
                {shown.map((d) => (
                  <tr key={d.id}>
                    <td className="cell-file">
                      {canView ? (
                        <button className="link-btn strong" onClick={() => setViewing(d)}>
                          {filenameParts(d.filename).map((part, i) => <Fragment key={i}>{i > 0 && <wbr />}{part}</Fragment>)}
                        </button>
                      ) : (
                        <span className="strong">{filenameParts(d.filename).map((part, i) => <Fragment key={i}>{i > 0 && <wbr />}{part}</Fragment>)}</span>
                      )}
                      {d.delete_pending && <span className="badge act-warn pending">delete pending</span>}
                      {d.self_submitted && (
                        <span className="badge act-info pending" title="Uploaded by the employee themself, not issued by HR">self-submitted</span>
                      )}
                    </td>
                    <td>
                      {retyping === d.id ? (
                        <select className="input input-sm" autoFocus defaultValue={d.doc_type} onBlur={() => setRetyping(null)} onChange={(e) => retype(d, e.target.value)}>
                          {!config?.doc_types.includes(d.doc_type) && <option value={d.doc_type}>{d.doc_type}</option>}
                          {config?.doc_types.map((t) => <option key={t} value={t}>{t}</option>)}
                        </select>
                      ) : (
                        <TypeBadge type={d.doc_type} source={d.type_source} />
                      )}
                    </td>
                    <td>
                      <div className="nowrap">{d.owner_name ?? "–"}</div>
                      <div className="muted small mono">{d.owner_employee_id}</div>
                    </td>
                    <td>{d.department ?? "–"}</td>
                    <td><ScanBadge isScan={d.is_scan} /></td>
                    <td className="nowrap">{formatDate(d.created_at)}</td>
                    {f?.retention && <td className="nowrap">{d.expires_at ? formatDate(d.expires_at) : <span className="muted">–</span>}</td>}
                    <td className="right">
                      <div className="row-actions">
                        {canView && <button className="btn btn-sm" onClick={() => setViewing(d)} title="View"><Eye size={15} /><span className="btn-label">View</span></button>}
                        {canDownload && <button className="btn btn-sm btn-ghost" onClick={() => download(d)} title="Download" data-tour="btn-download"><Download size={15} /></button>}
                        {!!user?.approvals?.some((a) => a !== "doc.upload" && a !== "doc.search") && (
                          <a className="btn btn-sm btn-ghost" title="Ask for approval (your level needs it for some actions)"
                            href={`#/approvals?action=${user.approvals.find((a) => a !== "doc.upload" && a !== "doc.search")}&doc=${encodeURIComponent(d.id)}`}><Stamp size={15} /></a>
                        )}
                        <CopyLinkButton id={d.id} />
                        {canRetype && (
                          <button className="btn btn-sm btn-ghost" onClick={() => setRetyping(d.id)} title="Change type"><Pencil size={15} /></button>
                        )}
                        {canProof && (
                          <button className="btn btn-sm btn-ghost" onClick={() => setProofOf(d)} title="Show vault bytes"><HardDrive size={15} /></button>
                        )}
                        {canDelete && !d.delete_pending && (
                          <button className="btn btn-sm btn-ghost danger" onClick={() => setDeleting(d)} title="Request delete"><Trash2 size={15} /></button>
                        )}
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {viewing && <DocumentViewer doc={viewing} onClose={() => setViewing(null)} />}
      {proofOf && <VaultProofModal doc={proofOf} onClose={() => setProofOf(null)} />}
      {deleting && (
        <Modal
          title={`Request delete · ${deleting.filename}`}
          onClose={() => setDeleting(null)}
          footer={
            <>
              <button className="btn btn-ghost" onClick={() => setDeleting(null)}>Cancel</button>
              <button className="btn btn-danger" disabled={busy || !reason.trim()} onClick={submitDelete}>
                <Trash2 size={16} /> Request delete
              </button>
            </>
          }
        >
          <p className="muted">Two-person rule: a different admin must approve before the document is destroyed.</p>
          <label className="field">
            <span>Reason</span>
            <textarea className="input" rows={3} value={reason} onChange={(e) => setReason(e.target.value)} autoFocus />
          </label>
        </Modal>
      )}
    </>
  );
}
