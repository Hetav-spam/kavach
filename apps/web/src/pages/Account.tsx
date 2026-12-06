import { useState, type FormEvent } from "react";
import { KeyRound, LogOut } from "lucide-react";
import { api, ApiError } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { StackedLogo } from "../components/Logo";
import { useToast } from "../components/Toast";
import { MyDataCard } from "../components/DataRequests";
import { TwoFactorCard, TwoFactorSetup } from "../components/TwoFactor";

/** Change password form. `forced` = shown full-screen after an admin set a temporary password. */
export function PasswordForm({ forced = false }: { forced?: boolean }) {
  const { setSession } = useAuth();
  const toast = useToast();
  const [current, setCurrent] = useState("");
  const [next, setNext] = useState("");
  const [confirm, setConfirm] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    if (next !== confirm) return setError("The two new passwords don't match.");
    setBusy(true);
    setError(null);
    try {
      const res = await api.changePassword(current, next);
      setSession(res.token, res.user);
      setCurrent(""); setNext(""); setConfirm("");
      toast.success("Password changed. Other sessions were signed out.");
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not change the password.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <form className="card stack" onSubmit={submit}>
      <h3><KeyRound size={18} /> {forced ? "Choose your own password" : "Change password"}</h3>
      {forced && <p className="muted">Your admin gave you a temporary password. Choose a new one to continue.</p>}
      <label className="field"><span>{forced ? "Temporary password" : "Current password"}</span>
        <input className="input" type="password" value={current} onChange={(e) => setCurrent(e.target.value)} required autoComplete="current-password" />
      </label>
      <label className="field"><span>New password (at least 10 characters)</span>
        <input className="input" type="password" value={next} onChange={(e) => setNext(e.target.value)} required minLength={10} autoComplete="new-password" />
      </label>
      <label className="field"><span>Confirm new password</span>
        <input className="input" type="password" value={confirm} onChange={(e) => setConfirm(e.target.value)} required minLength={10} autoComplete="new-password" />
      </label>
      {error && <div className="callout callout-bad">{error}</div>}
      <button className="btn btn-primary" disabled={busy}>{busy ? "Saving…" : "Save new password"}</button>
    </form>
  );
}

export function ForcedPasswordChange() {
  const { logout } = useAuth();
  return (
    <div className="login-page">
      <div className="login-brand"><StackedLogo height={72} /></div>
      <div className="stack" style={{ width: "min(400px, 100%)" }}>
        <PasswordForm forced />
        <button className="btn btn-ghost btn-block" onClick={logout}><LogOut size={16} /> Sign out</button>
      </div>
    </div>
  );
}

/** Admins must turn on two-factor sign-in before they can use Vaqard (VAQARD_ADMIN_2FA, on by default). */
export function ForcedTwoFactor() {
  const { logout } = useAuth();
  return (
    <div className="login-page">
      <div className="login-brand"><StackedLogo height={72} /></div>
      <div className="card stack" style={{ width: "min(440px, 100%)" }}>
        <div>
          <h2>Turn on two-factor sign-in</h2>
          <p className="muted">Your account can manage the whole company, so it needs a second step at sign-in: a code from an authenticator app on your phone.</p>
        </div>
        <TwoFactorSetup />
        <button className="btn btn-ghost btn-block" onClick={logout}><LogOut size={16} /> Sign out</button>
      </div>
    </div>
  );
}

export function Account() {
  const { user, logout, config } = useAuth();
  const toast = useToast();
  const everywhere = async () => {
    try {
      await api.signOutEverywhere();
      toast.success("Signed out on every device.");
      logout();
    } catch {
      /* toast */
    }
  };
  return (
    <>
      <PageHeader title="Account" subtitle={user ? `${user.name} · ${user.username} · ${user.role_label ?? user.role}` : undefined} />
      <div className="grid-2">
        <PasswordForm />
        <TwoFactorCard />
        <div className="card stack">
          <h3><LogOut size={18} /> Sessions</h3>
          <p className="muted">Lost a phone or signed in on a shared computer? End every session, including this one.</p>
          <button className="btn" onClick={everywhere}>Sign out everywhere</button>
        </div>
        {config?.features.data_requests && user?.employee_id && <MyDataCard />}
      </div>
    </>
  );
}
