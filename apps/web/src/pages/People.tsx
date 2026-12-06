import { useCallback, useEffect, useState, type FormEvent } from "react";
import { KeyRound, Mail, Plus, Send, Smartphone, UserCheck, UserX } from "lucide-react";
import { api, ApiError, APPROVABLE, type Account, type Employee } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { Modal } from "../components/Modal";
import { useToast } from "../components/Toast";
import { formatDate } from "../format";
import { SkeletonRows } from "../components/Skeleton";
import { ops } from "../ops";
import { PROTECTED_VIEWING } from "../protect";

const EMPTY_USER = { username: "", name: "", role: "", department: "", employee_id: "", email: "", temporary_password: "" };

/** people.manage: employees (document owners) and the accounts that sign in, at levels below the manager's own.
 * The server limits department-level managers to their department. */
export function People() {
  const { user, refreshConfig, config } = useAuth();
  const ownDept = user?.search_scope === "all" ? null : user?.department ?? null;
  const toast = useToast();
  const [users, setUsers] = useState<Account[] | null>(null);
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [roles, setRoles] = useState<{ name: string; label: string }[]>([]);
  const [emp, setEmp] = useState<Employee>({ employee_id: "", name: "", department: user?.search_scope === "all" ? "" : user?.department ?? "" });
  const [nu, setNu] = useState(EMPTY_USER);
  const [reset, setReset] = useState<Account | null>(null);
  const [rulesFor, setRulesFor] = useState<Account | null>(null);
  const [rules, setRules] = useState<string[]>([]);
  // New account: null = same approval rules as the role; a list = this person's own (only levels below yours).
  const [nuRules, setNuRules] = useState<string[] | null>(null);
  const toggleIn = (list: string[], a: string) => (list.includes(a) ? list.filter((x) => x !== a) : [...list, a]);
  const actionText = (a: string) => APPROVABLE.find(([k]) => k === a)?.[1] ?? a;
  const [tempPw, setTempPw] = useState("");
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      const [u, e, r] = await Promise.all([api.users(), api.employees(), api.roleNames()]);
      setUsers(u); setEmployees(e); setRoles(r);
      setNu((x) => (x.role || !r.length ? x : { ...x, role: r[0].name, department: x.department || ownDept || "" }));
    } catch {
      setUsers((x) => x ?? []);
    }
  }, []);
  useEffect(() => { void load(); }, [load]);

  const run = async (fn: () => Promise<unknown>, ok: string) => {
    setError(null);
    try {
      await fn();
      toast.success(ok);
      await load();
      return true;
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Something went wrong.");
      return false;
    }
  };

  const addEmployee = async (e: FormEvent) => {
    e.preventDefault();
    if (await run(() => api.createEmployee(emp), `Employee ${emp.employee_id} added`)) {
      setEmp({ employee_id: "", name: "", department: ownDept ?? "" });
      void refreshConfig();
    }
  };

  const addUser = async (e: FormEvent) => {
    e.preventDefault();
    const body = { ...nu, username: nu.username.trim().toLowerCase(), employee_id: nu.employee_id || null, email: nu.email.trim() || null,
      ...(nuRules ? { approvals: nuRules } : {}) };
    if (await run(() => api.createUser(body), `Account ${body.username} created. Share the temporary password privately.`)) {
      setNu({ ...EMPTY_USER, role: roles[0]?.name ?? "", department: ownDept ?? "" });
      setNuRules(null);
    }
  };

  const pickEmployee = (id: string) => {
    const e = employees.find((x) => x.employee_id === id);
    setNu({ ...nu, employee_id: id, name: e?.name ?? nu.name, department: e?.department ?? nu.department });
  };

  const setEmail = (u: Account) => {
    const email = window.prompt(`Work email for ${u.name}. Sign-in codes are sent here.`, u.email ?? "");
    if (email && email.trim() && email.trim().toLowerCase() !== u.email) {
      void run(() => api.updateUser(u.username, { email: email.trim() }), `Email saved for ${u.username}`);
    }
  };

  const transfer = (e: Employee) => {
    const dept = window.prompt(`Move ${e.name} to which department? Their documents move with them.`, e.department);
    if (dept && dept.trim() && dept.trim() !== e.department) {
      void run(() => api.updateEmployee(e.employee_id, { department: dept.trim() }), `${e.name} moved to ${dept.trim()}`);
    }
  };

  return (
    <>
      <PageHeader title="People" subtitle={`Employees own documents. Accounts sign in with a temporary password they must change. You can give out roles below your own level${ownDept ? `, in ${ownDept}` : ""}.`} />
      {error && <div className="callout callout-bad">{error}</div>}

      {config?.features.screen_protect && (
        <div className="card setting-row">
          <div>
            <h3>Where documents open</h3>
            <p className="muted small">
              {PROTECTED_VIEWING.find((m) => m.value === (config.protected_viewing ?? "anywhere"))?.hint}{" "}
              Screenshot attempts are recorded in the audit log either way.
            </p>
          </div>
          <div className="seg" role="radiogroup" aria-label="Where documents open">
            {PROTECTED_VIEWING.map((m) => {
              const on = (config.protected_viewing ?? "anywhere") === m.value;
              return (
                <button key={m.value} type="button" role="radio" aria-checked={on} className={`seg-btn${on ? " is-on" : ""}`}
                  onClick={() => {
                    if (on) return;
                    void run(() => api.setProtectedViewing(m.value), `Documents now open: ${m.label.toLowerCase()}`)
                      .then(() => refreshConfig());
                  }}>
                  {m.label}
                </button>
              );
            })}
          </div>
        </div>
      )}

      <div className="card">
        <h3>Accounts</h3>
        {users === null ? (
          <SkeletonRows label="Loading people" />
        ) : (
          <div className="table-wrap">
            <table className="table">
              <thead><tr><th>Name</th><th>Role</th><th>Department</th><th>Status</th><th className="right">Actions</th></tr></thead>
              <tbody>
                {users.map((u) => (
                  <tr key={u.username}>
                    <td><strong>{u.name}</strong><div className="muted small mono">{u.username}{u.employee_id && ` · ${u.employee_id}`}</div>{u.email && <div className="muted small">{u.email}</div>}</td>
                    <td>
                      {u.username === user?.username || u.manageable === false ? (
                        <span>{u.role_label ?? u.role}</span>
                      ) : (
                        <select className="input" value={u.role}
                          onChange={(e) => void run(() => api.updateUser(u.username, { role: e.target.value }), `${u.username} role changed`)}>
                          {!roles.some((r) => r.name === u.role) && <option value={u.role}>{u.role_label ?? u.role}</option>}
                          {roles.map((r) => <option key={r.name} value={r.name}>{r.label}</option>)}
                        </select>
                      )}
                    </td>
                    <td>{u.department}</td>
                    <td className="small">
                      {!u.active ? "Deactivated" : u.locked_until && new Date(u.locked_until) > new Date() ? `Locked until ${formatDate(u.locked_until)}`
                        : u.must_change_password ? "Temporary password" : "Active"}
                      {!!u.approvals?.length && <div className="muted small">Needs approval: {u.approvals.map(actionText).join(", ")}{u.approvals_own ? " (own)" : ""}</div>}
                    </td>
                    <td className="right">
                      {u.manageable !== false && <>
                      {u.username !== user?.username && (
                        <button className="btn btn-sm btn-ghost" title="Actions this person may do only after approval from above"
                          onClick={() => { setRulesFor(u); setRules(u.approvals ?? []); }}>Approvals</button>
                      )}
                      <button className="btn btn-sm btn-ghost" onClick={() => setEmail(u)}><Mail size={14} /> Email</button>
                      <button className="btn btn-sm btn-ghost" onClick={() => { setReset(u); setTempPw(""); }}><KeyRound size={14} /> Reset</button>
                      {u.totp_enabled && u.username !== user?.username && (
                        <button className="btn btn-sm btn-ghost" title="Lost phone: remove two-factor so they set it up again"
                          onClick={() => void run(() => api.resetTotp(u.username), `Two-factor sign-in reset for ${u.username}`)}><Smartphone size={14} /> Reset 2FA</button>
                      )}
                      {config?.features.email_invites && u.active && u.email && (
                        <button className="btn btn-sm btn-ghost" title="Email a link to choose a password (72 hours, works once)"
                          onClick={() => void run(() => ops.invite(u.username), `Invite emailed to ${u.email}`)}><Send size={14} /> Invite</button>
                      )}
                      {u.username !== user?.username && (u.active ? (
                        <button className="btn btn-sm btn-ghost" onClick={() => void run(() => api.updateUser(u.username, { active: false }), `${u.username} deactivated`)}><UserX size={14} /> Deactivate</button>
                      ) : (
                        <button className="btn btn-sm btn-ghost" onClick={() => void run(() => api.updateUser(u.username, { active: true }), `${u.username} reactivated`)}><UserCheck size={14} /> Reactivate</button>
                      ))}
                      </>}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      <div className="grid-2">
        <form className="card stack" onSubmit={addUser}>
          <h3>Add account</h3>
          <label className="field"><span>Employee record (optional for staff who own no documents)</span>
            <select className="input" value={nu.employee_id} onChange={(e) => pickEmployee(e.target.value)}>
              <option value="">No employee record</option>
              {employees.map((e) => <option key={e.employee_id} value={e.employee_id}>{e.name} · {e.employee_id}</option>)}
            </select>
          </label>
          <label className="field"><span>Full name</span>
            <input className="input" value={nu.name} onChange={(e) => setNu({ ...nu, name: e.target.value })} required minLength={2} />
          </label>
          <div className="grid-2">
            <label className="field"><span>Username</span>
              <input className="input" value={nu.username} onChange={(e) => setNu({ ...nu, username: e.target.value })} required pattern="[a-z0-9][a-z0-9._\-]{1,63}" />
            </label>
            <label className="field"><span>Role</span>
              <select className="input" value={nu.role} onChange={(e) => setNu({ ...nu, role: e.target.value })}>
                {roles.map((r) => <option key={r.name} value={r.name}>{r.label}</option>)}
              </select>
            </label>
          </div>
          <label className="field"><span>Department</span>
            <input className="input" value={nu.department} onChange={(e) => setNu({ ...nu, department: e.target.value })} required minLength={2} readOnly={!!ownDept} />
          </label>
          <label className="field"><span>Work email{config?.features.email_otp ? "" : " (optional)"}</span>
            <input className="input" type="email" value={nu.email} onChange={(e) => setNu({ ...nu, email: e.target.value })} required={!!config?.features.email_otp} maxLength={254} autoComplete="off" />
          </label>
          <label className="field"><span>Temporary password (at least 10 characters)</span>
            <input className="input" value={nu.temporary_password} onChange={(e) => setNu({ ...nu, temporary_password: e.target.value })} required minLength={10} autoComplete="off" />
          </label>
          <fieldset className="field">
            <span>Needs approval from above</span>
            <label className="check">
              <input type="checkbox" checked={nuRules === null} onChange={() => setNuRules(nuRules === null ? [] : null)} />
              <span>Same as the role</span>
            </label>
            {nuRules !== null && (
              <div className="checks">
                {APPROVABLE.map(([a, text]) => (
                  <label key={a} className="check">
                    <input type="checkbox" checked={nuRules.includes(a)} onChange={() => setNuRules(toggleIn(nuRules, a))} />
                    <span>{text}</span>
                  </label>
                ))}
              </div>
            )}
            <small className="muted">Only for levels below yours. Only actions the role allows count.</small>
          </fieldset>
          <button className="btn btn-primary"><Plus size={16} /> Create account</button>
        </form>

        <div className="card stack">
          <h3>Employees</h3>
          <form className="stack" onSubmit={addEmployee}>
            <div className="grid-2">
              <label className="field"><span>Employee ID</span>
                <input className="input" value={emp.employee_id} onChange={(e) => setEmp({ ...emp, employee_id: e.target.value })} required pattern="[A-Za-z0-9][A-Za-z0-9_\-]{0,31}" />
              </label>
              <label className="field"><span>Department</span>
                <input className="input" value={emp.department} onChange={(e) => setEmp({ ...emp, department: e.target.value })} required minLength={2} readOnly={!!ownDept} />
              </label>
            </div>
            <label className="field"><span>Full name</span>
              <input className="input" value={emp.name} onChange={(e) => setEmp({ ...emp, name: e.target.value })} required minLength={2} />
            </label>
            <button className="btn"><Plus size={16} /> Add employee</button>
          </form>
          <ul className="proof-list">
            {employees.map((e) => (
              <li key={e.employee_id} className="proof-item">
                <div className="proof-head">
                  <span><strong>{e.name}</strong> <span className="muted small mono">{e.employee_id}</span></span>
                  <button className="btn btn-sm btn-ghost" onClick={() => transfer(e)}>{e.department} · Move</button>
                </div>
              </li>
            ))}
          </ul>
        </div>
      </div>

      {rulesFor && (
        <Modal title={`Approval rules for ${rulesFor.name}`} onClose={() => setRulesFor(null)}
          footer={<>
            <button className="btn btn-ghost" onClick={async () => { if (await run(() => api.updateUser(rulesFor.username, { approvals: null }), `${rulesFor.username} follows the role's rules`)) setRulesFor(null); }}>
              Use the role's rules</button>
            <button className="btn btn-primary" onClick={async () => { if (await run(() => api.updateUser(rulesFor.username, { approvals: rules }), `Approval rules saved for ${rulesFor.username}`)) setRulesFor(null); }}>
              Save for this person</button>
          </>}>
          <p className="muted">Ticked actions need approval from someone above {rulesFor.name} each time. Only someone ranked above their level can change this, and saving signs them out so it applies at once.</p>
          <div className="checks">
            {APPROVABLE.map(([a, text]) => (
              <label key={a} className="check">
                <input type="checkbox" checked={rules.includes(a)} onChange={() => setRules(toggleIn(rules, a))} />
                <span>{text}</span>
              </label>
            ))}
          </div>
        </Modal>
      )}

      {reset && (
        <Modal title={`Reset password for ${reset.username}`} onClose={() => setReset(null)}
          footer={<button className="btn btn-primary" disabled={tempPw.length < 10}
            onClick={async () => { if (await run(() => api.resetPassword(reset.username, tempPw), `Temporary password set for ${reset.username}; account unlocked`)) setReset(null); }}>
            Set temporary password</button>}>
          <p className="muted">They will be signed out everywhere and must choose a new password at next sign-in.</p>
          <label className="field"><span>Temporary password (at least 10 characters)</span>
            <input className="input" value={tempPw} onChange={(e) => setTempPw(e.target.value)} autoFocus autoComplete="off" />
          </label>
        </Modal>
      )}
    </>
  );
}
