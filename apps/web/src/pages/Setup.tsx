import { useState, type FormEvent } from "react";
import { Building2, Check } from "lucide-react";
import { api, ApiError } from "../api";
import { useAuth } from "../auth";
import { Wordmark } from "../components/Logo";

/** First run of a new install: create the company and its first admin. The server refuses once any user exists. */
export function Setup() {
  const { setSession, refreshConfig } = useAuth();
  const [f, setF] = useState({ company: "", name: "", username: "", password: "", confirm: "", employee_id: "", department: "" });
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const set = (k: keyof typeof f) => (e: { target: { value: string } }) => setF({ ...f, [k]: e.target.value });

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    if (f.password !== f.confirm) return setError("The two passwords don't match.");
    setBusy(true);
    setError(null);
    try {
      const { confirm: _c, ...body } = f;
      const res = await api.setup({ ...body, username: body.username.trim().toLowerCase() });
      setSession(res.token, res.user);
      await refreshConfig();
      location.hash = "#/people";
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Setup failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="login-page">
      <div className="login-hero">
        <Wordmark size={44} />
        <h2>Set up Kavach for your company.</h2>
        <ul>
          <li><Check size={16} /> You become the first admin</li>
          <li><Check size={16} /> Then add HR staff and employees from People</li>
          <li><Check size={16} /> Everyone else gets a temporary password they must change</li>
        </ul>
      </div>
      <form className="login-card card stack" onSubmit={submit}>
        <h1><Building2 size={22} /> First-time setup</h1>
        <label className="field"><span>Company name</span>
          <input className="input" value={f.company} onChange={set("company")} required minLength={2} maxLength={120} autoFocus />
        </label>
        <label className="field"><span>Your full name</span>
          <input className="input" value={f.name} onChange={set("name")} required minLength={2} maxLength={80} autoComplete="name" />
        </label>
        <div className="grid-2">
          <label className="field"><span>Employee ID</span>
            <input className="input" value={f.employee_id} onChange={set("employee_id")} required pattern="[A-Za-z0-9][A-Za-z0-9_\-]{0,31}" />
          </label>
          <label className="field"><span>Department</span>
            <input className="input" value={f.department} onChange={set("department")} required minLength={2} maxLength={60} />
          </label>
        </div>
        <label className="field"><span>Username</span>
          <input className="input" value={f.username} onChange={set("username")} required pattern="[a-z0-9][a-z0-9._\-]{1,63}" autoComplete="username" />
        </label>
        <label className="field"><span>Password (at least 10 characters)</span>
          <input className="input" type="password" value={f.password} onChange={set("password")} required minLength={10} autoComplete="new-password" />
        </label>
        <label className="field"><span>Confirm password</span>
          <input className="input" type="password" value={f.confirm} onChange={set("confirm")} required minLength={10} autoComplete="new-password" />
        </label>
        {error && <div className="callout callout-bad">{error}</div>}
        <button className="btn btn-primary btn-block" disabled={busy}>{busy ? "Setting up…" : "Create company and admin"}</button>
      </form>
    </div>
  );
}
