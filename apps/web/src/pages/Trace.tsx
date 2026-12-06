import { useState, type FormEvent } from "react";
import { Fingerprint, Upload } from "lucide-react";
import { ApiError, api, type TraceResult } from "../api";
import { PageHeader } from "../components/Layout";
import { formatDate } from "../format";

/** Trace a leaked copy back to the view or download it came from (KAVACH_FEATURES=leak_tracer). */
export function Trace() {
  const [result, setResult] = useState<TraceResult | null>(null);
  const [code, setCode] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const run = async (job: () => Promise<TraceResult>) => {
    setBusy(true);
    setError(null);
    setResult(null);
    try {
      setResult(await job());
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not trace this copy");
    } finally {
      setBusy(false);
    }
  };

  const byCode = (e: FormEvent) => {
    e.preventDefault();
    void run(() => api.traceCode(code));
  };

  const copy = result?.match?.copy;
  return (
    <>
      <PageHeader
        title="Trace a leak"
        subtitle="Every copy that leaves Kavach carries its own trace code: printed in the stamp (ref XXXX-XXXX) and hidden in the file."
      />
      <div className="stack">
      <div className="card stack">
        <label className="btn btn-primary" style={{ alignSelf: "flex-start" }}>
          <Upload size={16} /> {busy ? "Reading…" : "Upload the leaked copy"}
          <input type="file" hidden onChange={(e) => e.target.files?.[0] && void run(() => api.traceFile(e.target.files![0]))} />
        </label>
        <p className="muted small">PDF, Word, text or image (a screenshot or photo of a printout works if the ref code is readable). The file is read in memory and not stored.</p>
        <form className="row" onSubmit={byCode}>
          <input className="input mono" placeholder="Or type the ref code, e.g. K7Q2-M9XD" value={code} onChange={(e) => setCode(e.target.value)} maxLength={12} />
          <button className="btn" disabled={busy || code.trim().length < 8}>Look up</button>
        </form>
      </div>
      {error && <div className="callout callout-bad" role="alert">{error}</div>}
      {result && (
        <div className={`card stack ${result.found ? "" : "muted"}`}>
          {copy ? (
            <>
              <h3><Fingerprint size={18} /> This copy was {copy.action === "view" ? "viewed" : "downloaded"} by <b>{copy.username}</b></h3>
              <p>
                File <b>{copy.doc_name}</b> at {formatDate(copy.ts, true)} (audit entry #{copy.id}, trace code{" "}
                <span className="mono">{result.match!.code}</span>, found in the {result.match!.found_by}).
              </p>
              <p className="muted">Audit chain {result.chain_ok ? "verified intact, so this record has not been edited." : "is BROKEN: treat this record with care."}</p>
            </>
          ) : (
            <p>No Kavach trace code was found{result.candidates.length ? ` that matches a copy (codes seen: ${result.candidates.map((c) => c.code).join(", ")})` : ""}. The copy may not come from Kavach, or the stamp and hidden marks were removed.</p>
          )}
        </div>
      )}
      </div>
    </>
  );
}
