import { useEffect, useState, type ReactNode } from "react";
import { api, type AuditVerify } from "../api";
import { useAuth } from "../auth";
import { formatTime } from "../format";

export interface Fact {
  label: string;
  value: ReactNode;
}

/** Live audit-chain check, only for roles that may read the audit log. */
export function useChainCheck(): { result: AuditVerify | null; at: Date | null } {
  const { can } = useAuth();
  const allowed = can("audit.read");
  const [state, setState] = useState<{ result: AuditVerify | null; at: Date | null }>({ result: null, at: null });
  useEffect(() => {
    if (!allowed) return;
    api.auditVerify().then((r) => setState({ result: r, at: new Date() }), () => undefined);
  }, [allowed]);
  return state;
}

/** Cipher, key wrap and audit facts, all from the API. The audit fact is the live check when the role can run it. */
export function useProtectionFacts(): Fact[] {
  const { config } = useAuth();
  const { result, at } = useChainCheck();
  if (!config) return [];
  const facts: Fact[] = [
    { label: "Contents", value: config.file_cipher.split(",")[0] },
    { label: "Key wrap", value: config.key_wrap.split(" (")[0] },
  ];
  if (result && at) {
    facts.push({
      label: "Audit chain",
      value: (
        <span className="kv-chain-fact">
          <i className={result.ok ? "dot-ok" : "dot-bad"} aria-hidden="true" />
          {result.ok ? `Verified at ${formatTime(at)}` : `Broken at entry #${result.broken_at}`}
        </span>
      ),
    });
  } else {
    facts.push({ label: "Audit log", value: config.audit_chain.split(",")[0] });
  }
  return facts;
}

/** The navy brand card: one per screen (Documents and Security hero, employees' protection card, sign-in panel). */
export function BrandCard({
  eyebrow,
  title,
  text,
  actions,
  compact = false,
  heading = "h1",
  lead,
}: {
  eyebrow: string;
  title: string;
  text?: ReactNode;
  actions?: ReactNode;
  compact?: boolean;
  heading?: "h1" | "h2";
  /** Shown left of the copy, e.g. the vault-health ring on Security. */
  lead?: ReactNode;
}) {
  const facts = useProtectionFacts();
  const H = heading;
  return (
    <section className={`brandcard${compact ? " compact" : ""}`}>
      <div className="brandcard-head">
        {lead}
        <div className="brandcard-copy">
          <span className="eyebrow-gold">{eyebrow}</span>
          <H>{title}</H>
          {text && <p>{text}</p>}
        </div>
        {actions && <div className="brandcard-actions">{actions}</div>}
      </div>
      {facts.length > 0 && (
        <dl className="facts" data-tour="brand-facts">
          {facts.map((f) => (
            <div key={f.label}>
              <dt>{f.label}</dt>
              <dd>{f.value}</dd>
            </div>
          ))}
        </dl>
      )}
    </section>
  );
}
