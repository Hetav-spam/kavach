import { useCallback, useEffect, useState, type FormEvent } from "react";
import { FileWarning, FileDown, RefreshCw } from "lucide-react";
import { ApiError, api, type Incident } from "../api";
import { PageHeader } from "../components/Layout";
import { saveBlob } from "../components/download";
import { useToast } from "../components/Toast";
import { formatDate } from "../format";

const localNow = (minutes = 0) => {
  const d = new Date(Date.now() + minutes * 60_000);
  d.setMinutes(d.getMinutes() - d.getTimezoneOffset());
  return d.toISOString().slice(0, 16);
};
const toIso = (local: string) => (local ? new Date(local).toISOString() : "");

/** Admin: the 72-hour breach kit. An incident turns the audit log into the DPDP Board and CERT-In paperwork. */
export function Incidents() {
  const toast = useToast();
  const [items, setItems] = useState<Incident[]>([]);
  const [open, setOpen] = useState<Incident | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [form, setForm] = useState({ title: "", discovered: localNow(), started: localNow(-24 * 60), ended: "",
                                     suspects: "", description: "", contact: "" });

  const load = useCallback(async () => {
    try {
      setItems(await api.incidents());
    } catch {
      /* shell shows the error */
    }
  }, []);
  useEffect(() => {
    void load();
  }, [load]);

  const fail = (err: unknown) => setError(err instanceof ApiError ? err.message : "Something went wrong");

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const inc = await api.openIncident({
        title: form.title, discovered_at: toIso(form.discovered), started_at: toIso(form.started),
        ended_at: form.ended ? toIso(form.ended) : undefined, description: form.description, contact: form.contact,
        suspects: form.suspects.split(/[,\s]+/).filter(Boolean),
      });
      setOpen(inc);
      toast.success(`Incident opened: ${inc.documents?.length ?? 0} documents, ${inc.people?.length ?? 0} people affected`);
      void load();
    } catch (err) {
      fail(err);
    } finally {
      setBusy(false);
    }
  };

  const report = async (inc: Incident) => {
    try {
      saveBlob(await api.incidentReport(inc.id), `vaqard-breach-kit-${inc.id}.docx`);
    } catch (err) {
      fail(err);
    }
  };

  const saveMitigation = async (inc: Incident, mitigation: string) => {
    try {
      setOpen(await api.updateIncident(inc.id, { mitigation }));
      toast.success("Saved");
    } catch (err) {
      fail(err);
    }
  };

  const set = (k: keyof typeof form) => (e: { target: { value: string } }) => setForm({ ...form, [k]: e.target.value });
  return (
    <>
      <PageHeader
        title="Breach kit"
        subtitle="DPDP: tell the Data Protection Board and every affected person without delay, with a detailed report within 72 hours. CERT-In: report within 6 hours."
        actions={<button className="btn btn-ghost" onClick={load} aria-label="Refresh"><RefreshCw size={16} /></button>}
      />
      <div className="stack">
      {error && <div className="callout callout-bad" role="alert">{error}</div>}
      <form className="card stack" onSubmit={submit}>
        <h3><FileWarning size={18} /> Open an incident</h3>
        <label className="field"><span>Title</span><input className="input" required minLength={3} value={form.title} onChange={set("title")} placeholder="HR laptop left unlocked" /></label>
        <div className="grid-3">
          <label className="field"><span>When you became aware</span><input className="input" type="datetime-local" required value={form.discovered} onChange={set("discovered")} /></label>
          <label className="field"><span>Window starts</span><input className="input" type="datetime-local" required value={form.started} onChange={set("started")} /></label>
          <label className="field"><span>Window ends (blank = now)</span><input className="input" type="datetime-local" value={form.ended} onChange={set("ended")} /></label>
        </div>
        <label className="field"><span>Suspect accounts (usernames, comma separated; blank = all activity)</span><input className="input" value={form.suspects} onChange={set("suspects")} /></label>
        <label className="field"><span>What happened</span><textarea className="input" rows={3} value={form.description} onChange={set("description")} /></label>
        <label className="field"><span>Contact for questions (name, role, email, phone)</span><input className="input" value={form.contact} onChange={set("contact")} /></label>
        <button className="btn btn-primary" disabled={busy}>{busy ? "Working…" : "Open incident"}</button>
      </form>

      {open && (
        <div className="card stack">
          <h3>Incident #{open.id}: {open.title}</h3>
          <p>
            <b>{open.hours_left > 0 ? `${open.hours_left} hours left` : "72-hour deadline passed"}</b> for the Board report
            (due {formatDate(open.board_deadline, true)}). CERT-In due {formatDate(open.cert_in_deadline, true)}.
            {" "}{open.timeline?.length ?? 0} audit entries, {open.documents?.length ?? 0} documents, {open.people?.length ?? 0} people.
          </p>
          <label className="field"><span>Mitigation taken (goes into every notice)</span>
            <textarea className="input" rows={2} defaultValue={open.mitigation} onBlur={(e) => e.target.value !== open.mitigation && void saveMitigation(open, e.target.value)} />
          </label>
          <button className="btn btn-primary" onClick={() => void report(open)}><FileDown size={16} /> Download breach kit (Word)</button>
        </div>
      )}

      <div className="card">
        <h3>Incidents</h3>
        {items.length === 0 ? <p className="muted">No incidents yet.</p> : (
          <div className="table-wrap">
            <table className="table">
              <thead><tr><th>#</th><th>Title</th><th>Aware since</th><th>Board deadline</th><th>Status</th><th className="right" /></tr></thead>
              <tbody>
                {items.map((i) => (
                  <tr key={i.id}>
                    <td>{i.id}</td>
                    <td className="strong">{i.title}</td>
                    <td className="nowrap">{formatDate(i.discovered_at, true)}</td>
                    <td className="nowrap">{formatDate(i.board_deadline, true)}{i.status === "open" && i.hours_left > 0 && <span className="badge badge-warn ml">{i.hours_left} h</span>}</td>
                    <td>{i.status}</td>
                    <td className="right"><button className="btn btn-sm" onClick={() => void report(i)}><FileDown size={15} /> Kit</button></td>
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
