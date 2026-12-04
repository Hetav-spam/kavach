import { useState } from "react";
import { AlertTriangle, Award, Check, CheckCircle2, FileSearch, Lock, Search, Shield, ShieldCheck, Stamp, Upload } from "lucide-react";
import type { Milestone, Progress } from "../api";
import { formatDate } from "../format";
import { nextCheck, nextTask } from "../progress";

/** The setup checklist: ticks come from the server (design: SetupChecklist). Compact shows the next 3 + Show all. */
export function SetupChecklist({ progress, compact = false, onHide }: { progress: Progress; compact?: boolean; onHide?: () => void }) {
  const [all, setAll] = useState(!compact);
  const next = nextTask(progress);
  // Compact: three tasks starting at the next one (or the last three when it is near the end).
  const start = Math.max(0, Math.min(progress.tasks.findIndex((t) => !t.done), progress.tasks.length - 3));
  const shown = all ? progress.tasks : progress.tasks.slice(start, start + 3);
  const pct = Math.round((progress.done / Math.max(progress.total, 1)) * 100);
  return (
    <section className={`kv-checklist${compact ? " card kv-checklist-compact" : ""}`} aria-label="Setup checklist">
      <div className="kv-checklist-head">
        <strong>{progress.done === progress.total ? "Setup complete" : "Set up your vault"}</strong>
        <span className="mono small muted">{progress.done} of {progress.total}</span>
        {onHide && <button className="btn btn-ghost btn-sm" onClick={onHide}>Hide</button>}
      </div>
      <div className="kv-progress" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100} aria-label="Setup progress">
        <span style={{ width: `${pct}%` }} />
      </div>
      <ol>
        {shown.map((t) => (
          <li key={t.id} className={`kv-task${t.done ? " done" : ""}${t.id === next?.id ? " next" : ""}`}>
            <span className="kv-task-mark" aria-hidden="true">{t.done && <Check />}</span>
            <span className="kv-task-text">
              <b>{t.label}</b>
              {t.done ? (
                <span>Done {t.at ? formatDate(t.at) : ""}</span>
              ) : t.id === next?.id ? (
                <span>{t.hint} <a href={t.href}>Go</a></span>
              ) : null}
            </span>
            <span className="kv-sr">{t.done ? "done" : "not done"}</span>
          </li>
        ))}
      </ol>
      {compact && progress.tasks.length > 3 && (
        <button className="btn btn-ghost btn-sm" onClick={() => setAll((a) => !a)}>{all ? "Show less" : `Show all ${progress.total}`}</button>
      )}
    </section>
  );
}

/** Vault health ring on the navy card: score from checks the server can prove (design: VaultHealth). */
export function HealthRing({ score }: { score: number }) {
  return (
    <div className={`kv-ring${score === 100 ? " full" : ""}`} style={{ "--v": score } as React.CSSProperties} role="img" aria-label={`Vault health ${score} of 100`}>
      <span><b>{score}</b><small>of 100</small></span>
    </div>
  );
}

export function healthSentence(progress: Progress): string {
  const h = progress.health;
  if (!h) return "";
  const n = nextCheck(progress);
  const head = `${h.passed} of ${h.checks.length} checks pass.`;
  return n ? `${head} Next: ${n.action} (+${n.points}).` : `${head} Nothing to fix.`;
}

export function HealthChecks({ progress }: { progress: Progress }) {
  if (!progress.health) return null;
  return (
    <ul className="kv-checks">
      {progress.health.checks.map((c) => (
        <li key={c.id} className={c.ok ? "ok" : "todo"}>
          {c.ok ? <CheckCircle2 aria-hidden="true" /> : <AlertTriangle aria-hidden="true" />}
          <span>
            {c.label}
            {!c.ok && <> · <a href={c.href}>{c.action}</a></>}
          </span>
          <span className="pts">{c.ok ? `+${c.points}` : `0 / ${c.points}`}</span>
        </li>
      ))}
    </ul>
  );
}

const MILESTONE_ICON: Record<string, React.ReactNode> = {
  first_upload: <Upload />, scan: <FileSearch />, types: <Search />, chain: <ShieldCheck />, sealed: <Stamp />,
  two_keys: <Lock />, watchful: <Shield />,
};

export function Milestones({ items }: { items: Milestone[] }) {
  return (
    <div className="kv-milestones">
      {items.map((m) => (
        <div key={m.id} className={`kv-milestone${m.done ? "" : " locked"}`}>
          <span className="kv-milestone-icon" aria-hidden="true">{MILESTONE_ICON[m.id] ?? <Award />}</span>
          <b>{m.label}</b>
          <span>{m.done && m.earned ? `Earned ${formatDate(m.earned)}` : m.progress ? `${m.progress[0]} of ${m.progress[1]}` : "Not yet"}</span>
          {!m.done && m.progress && (
            <div className="kv-progress" aria-hidden="true"><span style={{ width: `${(m.progress[0] / m.progress[1]) * 100}%` }} /></div>
          )}
        </div>
      ))}
    </div>
  );
}

export function Streak({ streak }: { streak: NonNullable<Progress["streak"]> }) {
  const today = streak.days[streak.days.length - 1]?.date;
  return (
    <div className="kv-streak">
      <div className="kv-streak-days" role="img" aria-label={`Audit chain verified on ${streak.days.filter((d) => d.on).length} of the last 7 days`}>
        {streak.days.map((d) => (
          <span key={d.date} className={`${d.on ? "on" : ""}${d.date === today ? " today" : ""}`}>
            {new Date(`${d.date}T00:00:00Z`).toLocaleDateString("en-GB", { weekday: "narrow", timeZone: "UTC" })}
          </span>
        ))}
      </div>
      <span className="small muted">
        {streak.current > 0 ? `${streak.current}-day streak. ` : ""}Verify the chain once a day to keep it going.
      </span>
    </div>
  );
}
