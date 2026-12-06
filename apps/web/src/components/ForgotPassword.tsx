import { useState, type FormEvent } from "react";
import { ops } from "../ops";
import { Modal } from "./Modal";

/** "Forgot password?" on the sign-in screen (KAVACH_FEATURES=email_invites). Same answer whether or not the account exists. */
export function ForgotPassword() {
  const [open, setOpen] = useState(false);
  const [login, setLogin] = useState("");
  const [sent, setSent] = useState(false);
  const [busy, setBusy] = useState(false);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    try {
      await ops.forgot(login.trim());
    } catch {
      /* same message either way */
    }
    setSent(true);
    setBusy(false);
  };

  return (
    <>
      <button type="button" className="link-btn small" onClick={() => { setOpen(true); setSent(false); }}>Forgot password?</button>
      {open && (
        <Modal title="Reset your password" onClose={() => setOpen(false)}>
          {sent ? (
            <div className="stack">
              <p>If an account matches, we've emailed it a link to choose a new password. The link works for 30 minutes.</p>
              <p className="muted small">No email? Check spam, or ask your HR admin to reset your password.</p>
              <button className="btn btn-primary" onClick={() => setOpen(false)}>Done</button>
            </div>
          ) : (
            <form className="stack" onSubmit={submit}>
              <label className="field"><span>Username or work email</span>
                <input className="input" value={login} onChange={(e) => setLogin(e.target.value)} required autoFocus autoCapitalize="none" autoComplete="username" />
              </label>
              <button className="btn btn-primary" disabled={busy}>{busy ? "Sending…" : "Email me a link"}</button>
            </form>
          )}
        </Modal>
      )}
    </>
  );
}
