import { useState } from "react";
import { BadgeCheck, CircleX, Play, ShieldCheck, Stamp } from "lucide-react";
import { api, type ProofRun } from "../api";
import { useAuth } from "../auth";
import { BrandCard } from "../components/BrandCard";
import { useProgress } from "../components/Progress";
import { HealthChecks, HealthRing, healthSentence, Milestones, Streak } from "../components/ProgressViews";
import { useToast } from "../components/Toast";
import { formatDate } from "../format";

/** Security hero with the vault-health ring (KAVACH_FEATURES=guide); the plain proofs card otherwise. */
function SecurityHero() {
  const { user } = useAuth();
  const { progress, enabled } = useProgress();
  const toast = useToast();
  const [busy, setBusy] = useState<"" | "verify" | "seal">("");
  const act = async (kind: "verify" | "seal") => {
    setBusy(kind);
    try {
      if (kind === "verify") {
        const r = await api.auditVerify(true);
        if (r.ok) toast.success(`Chain intact: ${r.checked} entries checked.`);
        else toast.error(`Chain broken at entry #${r.broken_at}.`);
      } else {
        await api.auditSeal();
        toast.success("Checkpoint sealed with ML-DSA-65.");
      }
    } catch {
      /* toast shown by the client */
    } finally {
      setBusy("");
    }
  };
  if (!enabled) {
    return (
      <BrandCard
        eyebrow="Live checks"
        title="Security proofs"
        text="The 8 checks from our test sheet, run live against this vault. Read-only: tamper and edit attempts happen in memory or in a rolled-back transaction."
      />
    );
  }
  const scope = user?.search_scope === "all" ? "all departments" : `${user?.department ?? ""} department`;
  return (
    <>
      <BrandCard
        eyebrow={`Vault health · ${scope}`}
        title="Security"
        lead={progress?.health ? <HealthRing score={progress.health.score} /> : <span className="kv-skel kv-skel--ring kv-skel--on-brand" aria-hidden="true" />}
        text={progress?.health ? healthSentence(progress) : "Checking the vault…"}
        actions={
          <>
            <button className="btn btn-outline-brand" onClick={() => act("verify")} disabled={!!busy}>
              {busy === "verify" ? <span className="spinner" /> : <ShieldCheck size={16} />} Verify chain
            </button>
            <button className="btn btn-on-brand" onClick={() => act("seal")} disabled={!!busy}>
              {busy === "seal" ? <span className="spinner" /> : <Stamp size={16} />} Seal checkpoint
            </button>
          </>
        }
      />
      {progress?.health && (
        <div className="kv-progress-grid" style={{ marginTop: 20 }}>
          <div className="card">
            <h2 className="card-title">Checks</h2>
            <HealthChecks progress={progress} />
          </div>
          <div className="card">
            <h2 className="card-title">Chain streak</h2>
            {progress.streak && <Streak streak={progress.streak} />}
            <h2 className="card-title" style={{ marginTop: 20 }}>Milestones</h2>
            <Milestones items={progress.milestones} />
          </div>
        </div>
      )}
    </>
  );
}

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
        <SecurityHero />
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
