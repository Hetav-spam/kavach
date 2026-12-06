import { useState, type FormEvent } from "react";
import { Copy, Download, ShieldCheck, Smartphone } from "lucide-react";
import { api, ApiError, type TotpEnrolment } from "../api";
import { useAuth } from "../auth";
import { saveBlob } from "./download";

/** Turn on two-factor sign-in with an authenticator app: scan, confirm one code, save the backup codes. */
export function TwoFactorSetup({ onDone }: { onDone?: () => void }) {
  const { setSession } = useAuth();
  const [enrol, setEnrol] = useState<TotpEnrolment | null>(null);
  const [code, setCode] = useState("");
  const [codes, setCodes] = useState<string[] | null>(null);
  const [saved, setSaved] = useState(false);
  const [pendingSession, setPendingSession] = useState<Parameters<typeof setSession> | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const start = async () => {
    setError(null);
    try {
      setEnrol(await api.totpStart());
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not start the set-up.");
    }
  };

  const confirm = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const res = await api.totpEnable(code);
      setCodes(res.backup_codes);
      setPendingSession([res.token, res.user]);  // applied after the codes are saved, so this screen stays up
    } catch (err) {
      setCode("");
      setError(err instanceof ApiError ? err.message : "Could not check the code.");
    } finally {
      setBusy(false);
    }
  };

  const finish = () => {
    if (pendingSession) setSession(...pendingSession);
    onDone?.();
  };

  if (codes) {
    const text = `Kavach backup codes (each works once)\n\n${codes.join("\n")}\n`;
    return (
      <div className="stack">
        <h3><ShieldCheck size={18} /> Save your backup codes</h3>
        <p className="muted">If you lose your phone, each of these codes signs you in once. Keep them somewhere safe, away from your phone. They won't be shown again.</p>
        <ul className="mono backup-codes" style={{ columns: 2, listStyle: "none", padding: 0, margin: 0 }}>
          {codes.map((c) => <li key={c}>{c}</li>)}
        </ul>
        <div className="grid-2">
          <button type="button" className="btn" onClick={() => saveBlob(new Blob([text], { type: "text/plain" }), "kavach-backup-codes.txt")}><Download size={16} /> Download</button>
          <button type="button" className="btn" onClick={() => void navigator.clipboard?.writeText(text)}><Copy size={16} /> Copy</button>
        </div>
        <label className="check">
          <input type="checkbox" checked={saved} onChange={(e) => setSaved(e.target.checked)} />
          <span>I have saved my backup codes.</span>
        </label>
        <button className="btn btn-primary btn-block" disabled={!saved} onClick={finish}>Done</button>
      </div>
    );
  }

  if (!enrol) {
    return (
      <div className="stack">
        <p className="muted">Use an authenticator app such as Google Authenticator, Microsoft Authenticator or 1Password. You'll enter a code from it each time you sign in.</p>
        {error && <div className="callout callout-bad" role="alert">{error}</div>}
        <button type="button" className="btn btn-primary btn-block" onClick={() => void start()}><Smartphone size={16} /> Set up two-factor sign-in</button>
      </div>
    );
  }

  return (
    <form className="stack" onSubmit={confirm}>
      <ol className="stack" style={{ paddingLeft: "1.2rem", margin: 0 }}>
        <li>Scan this code with your authenticator app.</li>
        <li>Enter the 6-digit code the app shows.</li>
      </ol>
      <img src={enrol.qr} alt="QR code for your authenticator app" width={200} height={200} style={{ alignSelf: "center", borderRadius: 8 }} />
      <p className="muted small">Can't scan? On your phone, <a href={enrol.uri}>open the app with this link</a>, or type this key: <span className="mono">{enrol.secret}</span></p>
      <label className="field"><span>Code from the app</span>
        <input className="otp-input mono" value={code} onChange={(e) => setCode(e.target.value.replace(/\D/g, "").slice(0, 6))}
               inputMode="numeric" autoComplete="one-time-code" maxLength={6} placeholder="••••••" required autoFocus />
      </label>
      {error && <div className="callout callout-bad" role="alert">{error}</div>}
      <button className="btn btn-primary btn-block" disabled={busy || code.length !== 6}>{busy ? "Checking…" : "Turn on two-factor sign-in"}</button>
    </form>
  );
}

/** Account page card: status, set-up, and turning it off (only where the company does not require it). */
export function TwoFactorCard() {
  const { user, setSession } = useAuth();
  const [password, setPassword] = useState("");
  const [code, setCode] = useState("");
  const [error, setError] = useState<string | null>(null);
  if (!user) return null;
  const off = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    try {
      const res = await api.totpDisable(password, code);
      setSession(res.token, res.user);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not turn it off.");
    }
  };
  return (
    <div className="card stack">
      <h3><Smartphone size={18} /> Two-factor sign-in</h3>
      {!user.totp_enabled ? <TwoFactorSetup /> : user.totp_required ? (
        <p className="muted">On. Admins must keep it on. Lost your phone? Another admin can reset it from People.</p>
      ) : (
        <form className="stack" onSubmit={off}>
          <p className="muted">On. To turn it off, confirm your password and a current code.</p>
          <input className="input" type="password" placeholder="Password" value={password} onChange={(e) => setPassword(e.target.value)} required autoComplete="current-password" />
          <input className="input mono" placeholder="Code or backup code" value={code} onChange={(e) => setCode(e.target.value.slice(0, 12))} required />
          {error && <div className="callout callout-bad" role="alert">{error}</div>}
          <button className="btn">Turn off</button>
        </form>
      )}
    </div>
  );
}
