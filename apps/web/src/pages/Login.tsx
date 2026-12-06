import { useState, type FormEvent } from "react";
import { Lock, ShieldCheck, User as UserIcon, Users } from "lucide-react";
import type { ReactNode } from "react";
import { useAuth, type OtpPending } from "../auth";
import { ApiError } from "../api";
import { StackedLogo, Wordmark } from "../components/Logo";
import { useProtectionFacts } from "../components/BrandCard";
import { OtpStep } from "../components/OtpStep";
import { ForgotPassword } from "../components/ForgotPassword";
import { isNativeApp, serverBase, setServer } from "../native";

export function Login() {
  const { login, config } = useAuth();
  const demo = config?.demo ?? null;
  const facts = useProtectionFacts();
  const icon = (label: string): ReactNode =>
    label === "Admin" ? <ShieldCheck size={18} /> : label === "HR" ? <Users size={18} /> : <UserIcon size={18} />;
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [pending, setPending] = useState<OtpPending | null>(null);

  const enter = () => {
    if (!location.hash || location.hash === "#/") location.hash = "#/documents";
  };

  const doLogin = async (u: string, p: string) => {
    setBusy(true);
    setError(null);
    try {
      const next = await login(u, p);
      if (next) {
        setPending(next);
        setPassword("");
      } else enter();
    } catch (e) {
      setError(e instanceof ApiError ? (e.status === 401 ? "Wrong username or password." : e.message) : "Sign-in failed.");
    } finally {
      setBusy(false);
    }
  };

  const submit = (e: FormEvent) => {
    e.preventDefault();
    void doLogin(username.trim(), password);
  };

  return (
    <div className="login-split">
      <section className="login-panel" aria-label="About Vaqard">
        <div className="stripe" aria-hidden="true"><i /><i /><i /></div>
        {config?.features.site ? (
          <a href="/" aria-label="Vaqard website"><Wordmark size={34} onDark /></a>
        ) : (
          <Wordmark size={34} onDark />
        )}
        <div className="login-panel-copy">
          <span className="eyebrow-gold">{config?.company ? `${config.company} · HR vault` : "HR vault"}</span>
          <h1>Encrypted HR documents, with proof.</h1>
          <p>Offer letters, payslips and IDs are encrypted before they are stored. Each person sees only what their role allows, and every view is written to a tamper-evident log.</p>
        </div>
        <dl className="login-facts">
          {facts.map((f) => (
            <div key={f.label}><dt>{f.label}</dt><dd>{f.value}</dd></div>
          ))}
        </dl>
      </section>
      <main className="login-page">
      <div className="login-brand phone-only">
        <StackedLogo height={80} />
      </div>
      <div className="login-card card">
        {pending ? (
          <OtpStep pending={pending} onDone={enter} onBack={(reason) => { setPending(null); setError(reason ?? null); }} />
        ) : (<>
        <h2>Sign in</h2>
        <p className="muted" style={{ marginBottom: 20 }}>Use the username your HR admin gave you.</p>
        <form onSubmit={submit} className="stack">
          <label className="field">
            <span>Username</span>
            <input value={username} onChange={(e) => setUsername(e.target.value)} autoComplete="username" autoCapitalize="none" autoFocus required />
          </label>
          <label className="field">
            <span>Password</span>
            <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} autoComplete="current-password" required />
          </label>
          {error && <div className="callout callout-bad" role="alert">{error}</div>}
          <button className="btn btn-primary btn-lg btn-block" disabled={busy}>
            {busy ? <><span className="spinner" /> Signing in…</> : "Sign in"}
          </button>
        </form>
        {config?.features.email_invites && <p style={{ marginTop: 12, textAlign: "center" }}><ForgotPassword /></p>}
        <p className="login-foot"><Lock size={14} /> Every sign-in is recorded in the audit log.</p>

        {demo && (
          <div className="demo">
            <div className="label">Demo login (fictional data)</div>
            <div className="demo-grid">
              {demo.logins.slice(0, 3).map((d) => (
                <button key={d.username} className="demo-btn" disabled={busy} onClick={() => doLogin(d.username, demo.password)}>
                  {icon(d.label)}
                  <strong>{d.label}</strong>
                  <span className="mono small">{d.username}</span>
                  <span className="muted small">{d.hint}</span>
                </button>
              ))}
            </div>
            {demo.logins.length > 3 && (
              <details className="more-demo">
                <summary>More demo users</summary>
                <ul>
                  {demo.logins.slice(3).map((d) => (
                    <li key={d.username}>
                      <button className="link-btn" disabled={busy} onClick={() => doLogin(d.username, demo.password)}>
                        {d.username}
                      </button>
                      <span className="muted small"> {d.hint}</span>
                    </li>
                  ))}
                </ul>
                <p className="muted small">All demo passwords: <span className="mono">{demo.password}</span></p>
              </details>
            )}
          </div>
        )}
        </>)}
      </div>
      {isNativeApp() && (
        <p className="login-after muted small">
          Connected to <span className="mono">{serverBase().replace(/^https?:\/\//, "")}</span>{" · "}
          <button type="button" className="link-btn" onClick={() => { setServer(null); location.reload(); }}>Change</button>
        </p>
      )}
      </main>
    </div>
  );
}
