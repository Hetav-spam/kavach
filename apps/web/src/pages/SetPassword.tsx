import { useEffect, useState, type FormEvent } from "react";
import { KeyRound } from "lucide-react";
import { ApiError } from "../api";
import { ops } from "../ops";
import { StackedLogo } from "../components/Logo";

/** The token in an emailed link: #/set-password?t=<token>. */
export function linkToken(hash: string): string | null {
  const m = /^#\/?set-password\?(.*)$/.exec(hash);
  return m ? new URLSearchParams(m[1]).get("t") : null;
}

/** Choose a password from an emailed invite or reset link (VAQARD_FEATURES=email_invites). Works signed out. */
export function SetPassword() {
  const token = linkToken(location.hash) ?? "";
  const [info, setInfo] = useState<{ purpose: string; name: string; username: string } | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [next, setNext] = useState("");
  const [confirm, setConfirm] = useState("");
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(false);

  useEffect(() => {
    // Keep the token out of the address bar and browser history once it is read.
    history.replaceState(null, "", `${location.pathname}#/set-password`);
    ops.checkLink(token).then(setInfo, (e) => setError(e instanceof ApiError ? e.message : "This link is not valid."));
  }, [token]);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    if (next !== confirm) return setError("The two passwords don't match.");
    setBusy(true);
    setError(null);
    try {
      await ops.setPassword(token, next);
      setDone(true);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not save the password.");
    } finally {
      setBusy(false);
    }
  };

  const signIn = () => { location.hash = "#/documents"; location.reload(); };
  return (
    <div className="login-page">
      <div className="login-brand"><StackedLogo height={72} /></div>
      <div className="card stack" style={{ width: "min(420px, 100%)" }}>
        <h3><KeyRound size={18} /> {info?.purpose === "invite" ? "Welcome to Vaqard" : "Choose a new password"}</h3>
        {done ? (
          <>
            <p>Your password is saved. Sign in with your username <strong className="mono">{info?.username}</strong>.</p>
            <button className="btn btn-primary" onClick={signIn}>Go to sign in</button>
          </>
        ) : info ? (
          <form className="stack" onSubmit={submit}>
            <p className="muted">Hi {info.name}. Your username is <strong className="mono">{info.username}</strong>.</p>
            <label className="field"><span>New password (at least 10 characters)</span>
              <input className="input" type="password" value={next} onChange={(e) => setNext(e.target.value)} required minLength={10} autoComplete="new-password" autoFocus />
            </label>
            <label className="field"><span>Confirm password</span>
              <input className="input" type="password" value={confirm} onChange={(e) => setConfirm(e.target.value)} required minLength={10} autoComplete="new-password" />
            </label>
            {error && <div className="callout callout-bad" role="alert">{error}</div>}
            <button className="btn btn-primary" disabled={busy}>{busy ? "Saving…" : "Save password"}</button>
          </form>
        ) : error ? (
          <>
            <div className="callout callout-bad" role="alert">{error}</div>
            <button className="btn" onClick={signIn}>Back to sign in</button>
          </>
        ) : (
          <span className="spinner" />
        )}
      </div>
    </div>
  );
}
