import { useState, type FormEvent } from "react";
import { KeyRound, Lock, LogIn, ShieldCheck, User as UserIcon, Users } from "lucide-react";
import type { ReactNode } from "react";
import { useAuth } from "../auth";
import { ApiError } from "../api";
import { Wordmark } from "../components/Logo";

export function Login() {
  const { login, config } = useAuth();
  const demo = config?.demo ?? null;
  const icon = (label: string): ReactNode =>
    label === "Admin" ? <ShieldCheck size={18} /> : label === "HR" ? <Users size={18} /> : <UserIcon size={18} />;
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const doLogin = async (u: string, p: string) => {
    setBusy(true);
    setError(null);
    try {
      await login(u, p);
      if (!location.hash || location.hash === "#/") location.hash = "#/documents";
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
    <div className="login-page">
      <div className="login-hero">
        <Wordmark size={44} />
        <h2>Every HR document, encrypted at rest and searchable by the people allowed to see it.</h2>
        <ul>
          <li><Lock size={16} /> Per-file AES-256-GCM keys</li>
          <li><KeyRound size={16} /> Post-quantum hybrid key wrapping</li>
          <li><ShieldCheck size={16} /> Tamper-evident, signed audit trail</li>
        </ul>
      </div>
      <div className="login-card card">
        <h1>Sign in</h1>
        {config?.company && <p className="muted">{config.company}</p>}
        <form onSubmit={submit} className="stack">
          <label className="field">
            <span>Username</span>
            <input value={username} onChange={(e) => setUsername(e.target.value)} autoComplete="username" autoFocus required />
          </label>
          <label className="field">
            <span>Password</span>
            <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} autoComplete="current-password" required />
          </label>
          {error && <div className="callout callout-bad">{error}</div>}
          <button className="btn btn-primary btn-block" disabled={busy}>
            <LogIn size={16} /> {busy ? "Signing in…" : "Sign in"}
          </button>
        </form>
        <p className="crypto-line">
          <Lock size={13} /> Files are encrypted with AES-256-GCM; keys wrapped with ML-KEM-768 + X25519
        </p>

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
      </div>
    </div>
  );
}
