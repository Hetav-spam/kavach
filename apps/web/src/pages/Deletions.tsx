import { useCallback, useEffect, useState } from "react";
import { Check, RefreshCw, Trash2, X } from "lucide-react";
import { ApiError, api, type DeletionRequest } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { useToast } from "../components/Toast";
import { formatDate } from "../format";
import { SkeletonRows } from "../components/Skeleton";

export function Deletions() {
  const { user } = useAuth();
  const toast = useToast();
  const [items, setItems] = useState<DeletionRequest[] | null>(null);
  const [errors, setErrors] = useState<Record<number, string>>({});
  const [busy, setBusy] = useState<number | null>(null);

  const load = useCallback(async () => {
    try {
      const all = await api.deletions();
      setItems(all.filter((d) => !d.status || d.status === "pending"));
    } catch {
      setItems((x) => x ?? []);
    }
  }, []);

  useEffect(() => {
    void load();
  }, [load]);

  const act = async (d: DeletionRequest, kind: "approve" | "reject") => {
    setBusy(d.id);
    setErrors((e) => ({ ...e, [d.id]: "" }));
    try {
      if (kind === "approve") await api.approveDeletion(d.id);
      else await api.rejectDeletion(d.id);
      toast.success(kind === "approve" ? "Approved: document destroyed (keys shredded)" : "Request rejected");
      void load();
    } catch (err) {
      const msg = err instanceof ApiError ? `${err.message}${err.status ? ` (${err.status})` : ""}` : "Failed";
      setErrors((e) => ({ ...e, [d.id]: msg }));
    } finally {
      setBusy(null);
    }
  };

  return (
    <>
      <PageHeader
        title="Deletions"
        subtitle="Two-person rule: a delete needs one admin to request and a different admin to approve."
        actions={<button className="btn btn-ghost" onClick={load}><RefreshCw size={16} /></button>}
      />
      <div className="card">
        {items === null ? (
          <SkeletonRows label="Loading deletion requests" />
        ) : items.length === 0 ? (
          <div className="empty"><Trash2 size={34} /><p>No pending delete requests.</p></div>
        ) : (
          <div className="table-wrap">
            <table className="table">
              <thead>
                <tr><th>Document</th><th>Requested by</th><th>Reason</th><th>When</th><th className="right">Decision</th></tr>
              </thead>
              <tbody>
                {items.map((d) => (
                  <tr key={d.id}>
                    <td className="strong">{d.doc_name ?? `#${d.doc_id}`}</td>
                    <td>
                      {d.requested_by}
                      {d.requested_by === user?.username && <span className="badge badge-muted ml">you</span>}
                    </td>
                    <td>{d.reason}</td>
                    <td className="nowrap">{formatDate(d.created_at, true)}</td>
                    <td className="right">
                      <div className="row-actions">
                        <button className="btn btn-sm btn-danger" disabled={busy === d.id} onClick={() => act(d, "approve")}>
                          <Check size={15} /> Approve
                        </button>
                        <button className="btn btn-sm" disabled={busy === d.id} onClick={() => act(d, "reject")}>
                          <X size={15} /> Reject
                        </button>
                      </div>
                      {errors[d.id] && <div className="inline-error">{errors[d.id]}</div>}
                    </td>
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
