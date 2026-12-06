import { useEffect, useState, type FormEvent } from "react";
import { Download, KeyRound, Printer } from "lucide-react";
import { api, ApiError, tokenStore, type RecoveryKit } from "../api";
import { useAuth } from "../auth";
import { StackedLogo } from "../components/Logo";

const WARNING =
  "This is the only time Kavach will show your company's recovery key. Neither Harkeswanen nor anyone at Kavach can " +
  "see, reset or replace it. If your server is lost and you do not have this key, your encrypted documents cannot be " +
  "recovered.";

export function kitText(kit: RecoveryKit, when: Date): string {
  return [
    "KAVACH RECOVERY KIT",
    "===================",
    `Company:      ${kit.company}`,
    `Created:      ${when.toISOString().slice(0, 10)}`,
    `Fingerprint:  ${kit.fingerprint}`,
    "",
    "Recovery key:",
    kit.recovery_key,
    "",
    WARNING,
    "",
    "Store it offline: print this page and keep it in a safe, and keep a copy on an encrypted USB drive.",
    "Never email it, paste it into chat or store it in a shared drive.",
    "",
    "Kavach by Harkeswanen",
  ].join("\n");
}

/** Setup owner, once: download or print the company's master key, then confirm with its last 4 characters. */
export function RecoveryKitStep() {
  const { setSession, logout } = useAuth();
  const [kit, setKit] = useState<RecoveryKit | null>(null);
  const [saved, setSaved] = useState(false);
  const [stored, setStored] = useState(false);
  const [last4, setLast4] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    api.recoveryKit().then(setKit, (err) => setError(err instanceof ApiError ? err.message : "Could not load the kit."));
  }, []);

  const download = () => {
    if (!kit) return;
    const url = URL.createObjectURL(new Blob([kitText(kit, new Date())], { type: "text/plain" }));
    const a = Object.assign(document.createElement("a"), { href: url, download: `Kavach-Recovery-Kit-${kit.fingerprint}.txt` });
    a.click();
    URL.revokeObjectURL(url);
    setSaved(true);
  };

  const print = () => {
    window.print();
    setSaved(true);
  };

  const confirm = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await api.confirmRecoveryKit(last4.trim().toLowerCase());
      const token = tokenStore.get();
      if (token) setSession(token, await api.me());
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not confirm.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="login-page">
      <div className="login-brand no-print"><StackedLogo height={72} /></div>
      <div className="card stack" style={{ width: "min(560px, 100%)" }}>
        <div>
          <span className="eyebrow-gold">Last step of setup</span>
          <h2><KeyRound size={20} /> Save your Recovery Kit</h2>
        </div>
        <div className="callout callout-bad" role="note">{WARNING}</div>
        {kit ? (
          <>
            <dl className="stack" style={{ gap: 4 }}>
              <dt className="muted">Company</dt><dd>{kit.company}</dd>
              <dt className="muted">Fingerprint</dt><dd className="mono">{kit.fingerprint}</dd>
              <dt className="muted">Recovery key</dt>
              <dd className="mono" style={{ wordBreak: "break-all", fontSize: "1.05rem" }}>{kit.recovery_key}</dd>
            </dl>
            <div className="grid-2 no-print">
              <button type="button" className="btn btn-primary" onClick={download}><Download size={16} /> Download kit</button>
              <button type="button" className="btn" onClick={print}><Printer size={16} /> Print kit</button>
            </div>
            <form className="stack no-print" onSubmit={confirm}>
              <label className="field"><span>Type the last 4 characters of the recovery key</span>
                <input className="input mono" value={last4} onChange={(e) => setLast4(e.target.value)} required minLength={4}
                  maxLength={4} autoComplete="off" disabled={!saved} />
              </label>
              <label className="check">
                <input type="checkbox" checked={stored} onChange={(e) => setStored(e.target.checked)} disabled={!saved} />
                <span>I have stored the Recovery Kit offline and understand Kavach cannot show it again.</span>
              </label>
              {error && <div className="callout callout-bad" role="alert">{error}</div>}
              <button className="btn btn-primary btn-block" disabled={!saved || !stored || last4.length !== 4 || busy}>
                {busy ? <><span className="spinner" /> Confirming…</> : "I've saved it, open Kavach"}
              </button>
            </form>
          </>
        ) : error ? (
          <>
            <div className="callout callout-bad" role="alert">{error}</div>
            <button className="btn btn-ghost" onClick={logout}>Sign out</button>
          </>
        ) : (
          <span className="spinner" />
        )}
      </div>
    </div>
  );
}
