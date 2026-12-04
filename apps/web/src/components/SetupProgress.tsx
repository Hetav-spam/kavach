import { useEffect, useState } from "react";
import { Check, PartyPopper } from "lucide-react";
import { api } from "../api";
import { useAuth } from "../auth";
import { updateGuide, useGuide } from "../guide";
import { setupSteps, type SetupFacts } from "../progress";

/**
 * Gamification, as in Invaq: the admin's vault set-up checklist, ticked only from real data (accounts, employees,
 * documents, the live audit check, signed checkpoints, the guide). Celebrated once when complete, then hidden.
 */
export function SetupProgress({ documents }: { documents: number }) {
  const { user } = useAuth();
  const guide = useGuide(user?.username);
  const [facts, setFacts] = useState<Omit<SetupFacts, "documents" | "tourDone"> | null>(null);

  useEffect(() => {
    let live = true;
    Promise.all([api.users(), api.employees(), api.auditVerify()]).then(
      ([users, employees, verify]) =>
        live &&
        setFacts({
          hrAccounts: users.filter((u) => u.role === "hr" && u.active).length,
          employees: employees.length,
          chainOk: verify.ok,
          checkpoints: verify.checkpoints.length,
        }),
      () => undefined,
    );
    return () => {
      live = false;
    };
  }, [documents]);

  if (!user || !facts || guide.celebrated.includes("setup")) return null;
  const steps = setupSteps({ ...facts, documents, tourDone: guide.tourDone });
  const done = steps.filter((s) => s.done).length;
  const complete = done === steps.length;

  if (complete) {
    return (
      <div className="card setup-done" role="status">
        <span className="celebrate" aria-hidden="true">{Array.from({ length: 12 }, (_, i) => <i key={i} />)}</span>
        <PartyPopper size={28} />
        <div className="grow">
          <h3>Your vault is fully set up</h3>
          <p className="small muted">People, documents, a verified audit chain and a signed checkpoint: all six steps done.</p>
        </div>
        <button className="btn btn-primary" onClick={() => updateGuide(user.username, { celebrated: [...guide.celebrated, "setup"] })}>
          Great
        </button>
      </div>
    );
  }

  return (
    <section className="card setup" aria-label="Vault set-up">
      <div className="setup-head">
        <div>
          <h3>Set up your vault</h3>
          <p className="small muted">{done} of {steps.length} done</p>
        </div>
        <div className="setup-meter" role="progressbar" aria-valuemin={0} aria-valuemax={steps.length} aria-valuenow={done}>
          <span style={{ width: `${(done / steps.length) * 100}%` }} />
        </div>
      </div>
      <ol className="setup-steps">
        {steps.map((s) => (
          <li key={s.id} className={s.done ? "done" : ""}>
            <span className="setup-tick" aria-hidden="true">{s.done ? <Check size={14} /> : null}</span>
            {s.done ? <span>{s.label}</span> : <a href={s.href}>{s.label}</a>}
            <span className="sr-only">{s.done ? "done" : "not done"}</span>
          </li>
        ))}
      </ol>
    </section>
  );
}
