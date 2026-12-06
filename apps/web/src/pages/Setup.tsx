import { useState, type FormEvent } from "react";
import { Building2, KeyRound, MailCheck, ShieldCheck } from "lucide-react";
import { api, ApiError } from "../api";
import { useAuth, type OtpPending } from "../auth";
import { StackedLogo, Wordmark } from "../components/Logo";
import { OtpStep } from "../components/OtpStep";

/** First run of a new install: create the company and its first account, at the top of the role ladder. The server refuses once any user exists. */
export function Setup() {
  const { finish, refreshConfig, config } = useAuth();
  const emailOtp = !!config?.features.email_otp;
  const [f, setF] = useState({ company: "", name: "", email: "", username: "", password: "", confirm: "", employee_id: "", department: "", setup_code: "", role_label: "" });
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [pending, setPending] = useState<OtpPending | null>(null);
  const set = (k: keyof typeof f) => (e: { target: { value: string } }) => setF({ ...f, [k]: e.target.value });

  const enter = async () => {
    await refreshConfig();
    location.hash = "#/roles";
  };

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    if (f.password !== f.confirm) return setError("The two passwords don't match.");
    setBusy(true);
    setError(null);
    try {
      const { confirm: _c, email, ...body } = f;
      const next = finish(await api.setup({ ...body, username: body.username.trim().toLowerCase(), ...(email.trim() ? { email: email.trim() } : {}) }));
      if (next) setPending(next);
      else await enter();
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Setup failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="login-split">
      <section className="login-panel" aria-label="About Vaqard setup">
        <div className="stripe" aria-hidden="true"><i /><i /><i /></div>
        <Wordmark size={34} onDark />
        <div className="login-panel-copy">
          <span className="eyebrow-gold">First-time setup</span>
          <h1>Your company's own vault, in one step.</h1>
          <p>This server belongs to one company. You take the top role, shape your own ladder of roles and what each may do, then add people.</p>
        </div>
        <ol className="setup-steps">
          <li><Building2 size={18} /><span><b>Name the company</b> as staff will see it.</span></li>
          <li><KeyRound size={18} /><span><b>Create your account</b> with your own title. Passwords are stored as Argon2id hashes.</span></li>
          {emailOtp && <li><MailCheck size={18} /><span><b>Confirm your email</b> with a one-time code.</span></li>}
          <li><ShieldCheck size={18} /><span><b>Done.</b> Setup closes for good once an account exists.</span></li>
        </ol>
      </section>
      <main className="login-page">
        <div className="login-brand phone-only">
          <StackedLogo height={80} />
        </div>
        <div className="login-card card setup-card">
          {pending ? (
            // The company and admin already exist now: going back means signing in, which emails a fresh code.
            <OtpStep pending={pending} onDone={() => void enter()} onBack={() => void refreshConfig()} />
          ) : (
            <form className="stack" onSubmit={submit}>
              <div>
                <h2>Set up Vaqard</h2>
                <p className="muted">Each new user gets a temporary password that they must change at first sign-in.</p>
              </div>
              {config?.setup_locked && (
                <div className="callout callout-bad" role="alert">
                  Setup is locked on this server. Your Vaqard provider sets a setup code (VAQARD_SETUP_CODE, at least 12
                  characters) when the server is prepared for your company, then gives it to you.
                </div>
              )}
              <fieldset className="field-group">
                <legend>Company</legend>
                <label className="field"><span>Company name</span>
                  <input className="input" value={f.company} onChange={set("company")} required minLength={2} maxLength={120} autoFocus />
                </label>
                {config?.setup_code_required && (
                  <label className="field"><span>Setup code</span>
                    <input className="input" value={f.setup_code} onChange={set("setup_code")} required autoComplete="off" aria-describedby="setup-code-help" />
                    <small id="setup-code-help" className="muted">The code set on the server as VAQARD_SETUP_CODE.</small>
                  </label>
                )}
              </fieldset>
              <fieldset className="field-group">
                <legend>Your account</legend>
                <div className="grid-2">
                  <label className="field"><span>Full name</span>
                    <input className="input" value={f.name} onChange={set("name")} required minLength={2} maxLength={80} autoComplete="name" />
                  </label>
                  <label className="field"><span>Your title</span>
                    <input className="input" value={f.role_label} onChange={set("role_label")} required minLength={2} maxLength={60} placeholder="e.g. Director, HR Head" aria-describedby="title-help" />
                  </label>
                </div>
                <small id="title-help" className="muted">Becomes the top role, with every permission. Employee, Clerk, HR and Head of department roles start below it; rename or change them under Roles.</small>
                <label className="field"><span>Work email{emailOtp ? "" : " (optional)"}</span>
                  <input className="input" type="email" value={f.email} onChange={set("email")} required={emailOtp} maxLength={254} autoComplete="email" />
                  {emailOtp && <small className="muted">We email a sign-in code here now, and on each new browser.</small>}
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
                  <input className="input" value={f.username} onChange={set("username")} required pattern="[a-z0-9][a-z0-9._\-]{1,63}" autoComplete="username" autoCapitalize="none" />
                </label>
                <div className="grid-2">
                  <label className="field"><span>Password</span>
                    <input className="input" type="password" value={f.password} onChange={set("password")} required minLength={10} autoComplete="new-password" />
                  </label>
                  <label className="field"><span>Confirm password</span>
                    <input className="input" type="password" value={f.confirm} onChange={set("confirm")} required minLength={10} autoComplete="new-password" />
                  </label>
                </div>
                <small className="muted">At least 10 characters. A short sentence is easier to remember than symbols.</small>
              </fieldset>
              {error && <div className="callout callout-bad" role="alert">{error}</div>}
              <button className="btn btn-primary btn-lg btn-block" disabled={busy}>
                {busy ? <><span className="spinner" /> Setting up…</> : "Create company and account"}
              </button>
            </form>
          )}
        </div>
      </main>
    </div>
  );
}
