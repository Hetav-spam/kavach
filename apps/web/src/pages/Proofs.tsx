import { useState } from "react";
import { BadgeCheck, CircleX, Play, ShieldCheck } from "lucide-react";
import { api, type ProofRun } from "../api";
import { BrandCard } from "../components/BrandCard";
import { formatDate } from "../format";

/** Live security proofs: the deck's slide-5 test sheet, run against this vault right now. */
export function Proofs() {
  const [run, setRun] = useState<ProofRun | null>(null);
  const [busy, setBusy] = useState(false);

  const go = async () => {
    setBusy(true);
    try {
      setRun(await api.runProofs());
    } catch {
      /* toast shown by the client */
    } finally {
      setBusy(false);
    }
  };

  const allOk = run && run.passed === run.total;
  return (
    <>
      <div style={{ marginBottom: 20 }}>
        <BrandCard
          eyebrow="Live checks"
          title="Security proofs"
          text="The 8 checks from our test sheet, run live against this vault. Read-only: tamper and edit attempts happen in memory or in a rolled-back transaction."
        />
      </div>
      <div className="card integrity">
        <div className="integrity-main">
          <div>
            <div className="label">Live run</div>
            {!run ? (
              <p className="muted">Press Run to check encryption, tamper detection, OCR search, the role gate and the audit log.</p>
            ) : allOk ? (
              <div className="verdict verdict-ok">
                <ShieldCheck size={22} /> {run.passed}/{run.total} passed · {formatDate(run.ran_at)}
              </div>
            ) : (
              <div className="verdict verdict-bad">
                <CircleX size={22} /> {run.passed}/{run.total} passed · {formatDate(run.ran_at)}
              </div>
            )}
          </div>
          <div className="row-actions">
            <button className="btn btn-primary" onClick={go} disabled={busy}>
              {busy ? <span className="spinner" /> : <Play size={16} />} {run ? "Run again" : "Run all proofs"}
            </button>
          </div>
        </div>
      </div>

      {run && (
        <div className="card">
          <ul className="proof-list">
            {run.results.map((r) => (
              <li key={r.name} className="proof-item">
                <div className="proof-head">
                  <strong>{r.name}</strong>
                  {r.passed ? (
                    <span className="ok-text"><BadgeCheck size={18} /> Pass</span>
                  ) : (
                    <span className="bad-text"><CircleX size={18} /> Fail</span>
                  )}
                </div>
                <div className="muted small">{r.criterion}</div>
                <div className="small">{r.evidence}</div>
              </li>
            ))}
          </ul>
        </div>
      )}
    </>
  );
}
