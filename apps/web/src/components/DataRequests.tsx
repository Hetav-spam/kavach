import { useCallback, useEffect, useState } from "react";
import { Download, Trash2 } from "lucide-react";
import { ApiError } from "../api";
import { ops, type DataRequest } from "../ops";
import { formatDate } from "../format";
import { useToast } from "./Toast";

const LABEL = { export: "Copy of my data", erase: "Erase my data" } as const;

/** Account page card: an employee asks HR for a copy of their data or its erasure (VAQARD_FEATURES=data_requests). */
export function MyDataCard() {
  const toast = useToast();
  const [items, setItems] = useState<DataRequest[]>([]);
  const [busy, setBusy] = useState(false);
  const load = useCallback(() => ops.myDataRequests().then(setItems, () => undefined), []);
  useEffect(() => { void load(); }, [load]);

  const ask = async (kind: DataRequest["kind"]) => {
    if (kind === "erase" && !confirm("Ask your company to erase your documents and close your account? HR may have to keep some records by law.")) return;
    setBusy(true);
    try {
      await ops.askData(kind, "");
      toast.success(kind === "export" ? "Request sent. Your admin will prepare your data." : "Erasure request sent to your admin.");
      void load();
    } catch (e) {
      toast.error(e instanceof ApiError ? e.message : "Could not send the request.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="card stack">
      <h3><Download size={18} /> Your data</h3>
      <p className="muted">Under India's DPDP Act you can ask for a copy of your documents and records, or for them to be erased. Your admin handles the request.</p>
      <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
        <button className="btn" disabled={busy} onClick={() => void ask("export")} data-track="data_request_export"><Download size={16} /> Request a copy</button>
        <button className="btn btn-ghost" disabled={busy} onClick={() => void ask("erase")} data-track="data_request_erase"><Trash2 size={16} /> Request erasure</button>
      </div>
      {items.length > 0 && (
        <ul className="small" style={{ margin: 0, paddingLeft: 18 }}>
          {items.map((r) => (
            <li key={r.id}>{LABEL[r.kind]}: {r.status}{r.status === "rejected" && r.reason ? ` (${r.reason})` : ""} · {formatDate(r.created_at)}</li>
          ))}
        </ul>
      )}
    </div>
  );
}
