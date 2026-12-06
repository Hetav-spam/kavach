import { useEffect, useState, type FormEvent } from "react";
import { MailCheck, Smartphone } from "lucide-react";
import { api, ApiError } from "../api";
import { useAuth, type OtpPending } from "../auth";

const RESEND_SECONDS = 60;

/** KAVACH_FEATURES=email_otp: second step of sign-in or setup. The server emailed a 6-digit code to the account. */
export function OtpStep({ pending, onDone, onBack }: { pending: OtpPending; onDone: () => void; onBack: (reason?: string) => void }) {
  const [totp, setTotp] = useState<OtpPending | null>(pending.totp ? pending : null);
  if (totp) return <TotpStep pending={totp} onDone={onDone} onBack={onBack} />;
  return <EmailStep pending={pending} onDone={onDone} onBack={onBack} onTotp={setTotp} />;
}

/** Second factor from an authenticator app (admins always; anyone who turned it on). */
function TotpStep({ pending, onDone, onBack }: { pending: OtpPending; onDone: () => void; onBack: (reason?: string) => void }) {
  const { finish } = useAuth();
  const [code, setCode] = useState("");
  const [backup, setBackup] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      finish(await api.verifyTotp(pending.challenge, code));
      onDone();
    } catch (err) {
      setCode("");
      if (err instanceof ApiError && err.status === 410) return onBack(err.message);
      setError(err instanceof ApiError ? err.message : "Could not check the code.");
    } finally {
      setBusy(false);
    }
  };
  return (
    <form onSubmit={submit} className="stack otp-step">
      <div className="otp-icon" aria-hidden="true"><Smartphone size={22} /></div>
      <div>
        <h2>Two-factor sign-in</h2>
        <p className="muted">
          {backup ? "Enter one of the backup codes you saved when you set up two-factor sign-in. Each works once."
                  : "Open your authenticator app and enter the 6-digit code for Vaqard."}
        </p>
      </div>
      <label className="field">
        <span>{backup ? "Backup code" : "Authenticator code"}</span>
        <input
          className="otp-input mono"
          value={code}
          onChange={(e) => setCode(backup ? e.target.value.slice(0, 12) : e.target.value.replace(/\D/g, "").slice(0, 6))}
          inputMode={backup ? "text" : "numeric"}
          autoComplete="one-time-code"
          maxLength={backup ? 12 : 6}
          placeholder={backup ? "xxxx-xxxx" : "••••••"}
          autoFocus
          required
        />
      </label>
      {error && <div className="callout callout-bad" role="alert">{error}</div>}
      <button className="btn btn-primary btn-lg btn-block" disabled={busy || (backup ? code.length < 8 : code.length !== 6)}>
        {busy ? <><span className="spinner" /> Checking…</> : "Verify and continue"}
      </button>
      <div className="otp-actions small">
        <button type="button" className="link-btn" onClick={() => { setBackup(!backup); setCode(""); setError(null); }}>
          {backup ? "Use the authenticator app" : "Use a backup code"}
        </button>
        <button type="button" className="link-btn" onClick={() => onBack()}>Use a different account</button>
      </div>
      <p className="muted small">Lost your phone and your backup codes? Another admin can reset two-factor sign-in from People.</p>
    </form>
  );
}

function EmailStep({ pending, onDone, onBack, onTotp }: { pending: OtpPending; onDone: () => void; onBack: (reason?: string) => void; onTotp: (p: OtpPending) => void }) {
  const { finish } = useAuth();
  const [code, setCode] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [note, setNote] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [wait, setWait] = useState(RESEND_SECONDS);

  useEffect(() => {
    if (wait <= 0) return;
    const t = setTimeout(() => setWait(wait - 1), 1000);
    return () => clearTimeout(t);
  }, [wait]);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const next = finish(await api.verifyOtp(pending.challenge, code));
      if (next) return onTotp(next);  // the account also uses an authenticator app
      onDone();
    } catch (err) {
      setCode("");
      if (err instanceof ApiError && err.status === 410) return onBack(err.message);
      setError(err instanceof ApiError ? err.message : "Could not check the code.");
    } finally {
      setBusy(false);
    }
  };

  const resend = async () => {
    setError(null);
    setNote(null);
    try {
      await api.resendOtp(pending.challenge);
      setNote("A new code is on its way. The old one no longer works.");
      setWait(RESEND_SECONDS);
    } catch (err) {
      if (err instanceof ApiError && err.status === 410) return onBack(err.message);
      setError(err instanceof ApiError ? err.message : "Could not send a new code.");
    }
  };

  return (
    <form onSubmit={submit} className="stack otp-step">
      <div className="otp-icon" aria-hidden="true"><MailCheck size={22} /></div>
      <div>
        <h2>Check your email</h2>
        <p className="muted">
          We sent a 6-digit code to <strong>{pending.email}</strong>. It works once, for 10 minutes. This browser is then
          remembered, so you won't need a code here again until your password changes.
        </p>
      </div>
      <label className="field">
        <span>Sign-in code</span>
        <input
          className="otp-input mono"
          value={code}
          onChange={(e) => setCode(e.target.value.replace(/\D/g, "").slice(0, 6))}
          inputMode="numeric"
          autoComplete="one-time-code"
          pattern="\d{6}"
          maxLength={6}
          placeholder="••••••"
          aria-describedby="otp-help"
          autoFocus
          required
        />
      </label>
      {error && <div className="callout callout-bad" role="alert">{error}</div>}
      {note && <div className="callout" role="status">{note}</div>}
      <button className="btn btn-primary btn-lg btn-block" disabled={busy || code.length !== 6}>
        {busy ? <><span className="spinner" /> Checking…</> : "Verify and continue"}
      </button>
      <div id="otp-help" className="otp-actions small">
        <button type="button" className="link-btn" onClick={resend} disabled={wait > 0}>
          {wait > 0 ? `Send a new code in ${wait}s` : "Send a new code"}
        </button>
        <button type="button" className="link-btn" onClick={() => onBack()}>Use a different account</button>
      </div>
      <p className="muted small">No email? Check spam, or ask your HR admin to confirm the address on your account.</p>
    </form>
  );
}
