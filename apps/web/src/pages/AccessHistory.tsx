import { useEffect, useState } from "react";
import { Eye } from "lucide-react";
import { api, type AccessEntry } from "../api";
import { PageHeader } from "../components/Layout";
import { ActionBadge, RoleBadge } from "../components/Badges";
import { formatDate } from "../format";
import { SkeletonRows } from "../components/Skeleton";

/** "Who opened my file": every access anyone made to the signed-in employee's own documents. */
export function AccessHistory() {
  const [data, setData] = useState<{ entries: AccessEntry[]; documents: number } | null>(null);

  useEffect(() => {
    api.myAccess().then(setData).catch(() => setData({ entries: [], documents: 0 }));
  }, []);

  const others = data?.entries.filter((e) => e.action === "view" || e.action === "download").length ?? 0;
  return (
    <>
      <PageHeader
        title="Who opened my files"
        subtitle="Every upload, view, download, type change and refused attempt on documents that belong to you, from the tamper-evident audit log."
      />
      <div className="card">
        {!data ? (
          <SkeletonRows label="Loading activity" rows={4} />
        ) : data.entries.length === 0 ? (
          <div className="empty"><h3>Nobody else has opened your files yet.</h3><p className="small">Activity on your {data.documents} document(s) shows up here.</p></div>
        ) : (
          <>
            <p className="muted small" style={{ marginTop: 0 }}>
              <Eye size={14} /> {data.documents} document(s) · {others} view/download event(s) · {data.entries.length} event(s) in total
            </p>
            <div className="table-wrap">
              <table className="table table-compact">
                <thead>
                  <tr>
                    <th>When</th>
                    <th>Who</th>
                    <th>Action</th>
                    <th>Document</th>
                    <th>Detail</th>
                  </tr>
                </thead>
                <tbody>
                  {data.entries.map((e) => (
                    <tr key={e.id}>
                      <td>{formatDate(e.ts)}</td>
                      <td>
                        {e.username} <RoleBadge role={e.role} />
                      </td>
                      <td><ActionBadge action={e.action} /></td>
                      <td>{e.doc_name}</td>
                      <td className="muted small">{e.detail}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </>
        )}
      </div>
    </>
  );
}
