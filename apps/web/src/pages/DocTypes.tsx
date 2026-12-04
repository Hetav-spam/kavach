import { useCallback, useEffect, useState, type FormEvent } from "react";
import { Plus } from "lucide-react";
import { api, type DocTypeDef } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { useToast } from "../components/Toast";
import { SkeletonRows } from "../components/Skeleton";

export function DocTypes() {
  const toast = useToast();
  const { refreshConfig } = useAuth();
  const [types, setTypes] = useState<DocTypeDef[] | null>(null);
  const [name, setName] = useState("");
  const [keywords, setKeywords] = useState("");
  const [busy, setBusy] = useState(false);

  const load = useCallback(async () => {
    try {
      setTypes(await api.docTypes());
    } catch {
      setTypes((t) => t ?? []);
    }
  }, []);
  useEffect(() => {
    void load();
  }, [load]);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    const kw = keywords.split(",").map((k) => k.trim()).filter(Boolean);
    if (!name.trim()) return;
    setBusy(true);
    try {
      await api.createDocType({ name: name.trim(), keywords: kw });
      toast.success(`Type "${name.trim()}" added`);
      setName("");
      setKeywords("");
      void load();
      void refreshConfig(); // so upload/retype dropdowns pick it up
    } catch {
      /* toast */
    } finally {
      setBusy(false);
    }
  };

  return (
    <>
      <PageHeader title="Document types" subtitle="Keywords drive rule-based auto-classification on upload." />
      <div className="grid-2 grid-wide-left">
        <div className="card">
          {types === null ? (
            <SkeletonRows label="Loading document types" />
          ) : (
            <div className="table-wrap">
              <table className="table">
                <thead><tr><th>Type</th><th>Keywords</th></tr></thead>
                <tbody>
                  {types.map((t) => (
                    <tr key={t.name}>
                      <td className="strong nowrap">{t.name}</td>
                      <td>{(t.keywords ?? []).map((k) => <span key={k} className="chip">{k}</span>)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
        <form className="card stack" onSubmit={submit}>
          <h3>Add type</h3>
          <label className="field">
            <span>Name</span>
            <input className="input" value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g. visa_letter" required />
          </label>
          <label className="field">
            <span>Keywords (comma-separated)</span>
            <input className="input" value={keywords} onChange={(e) => setKeywords(e.target.value)} placeholder="visa, work permit, sponsorship" />
          </label>
          <button className="btn btn-primary" disabled={busy || !name.trim()}><Plus size={16} /> Add type</button>
        </form>
      </div>
    </>
  );
}
