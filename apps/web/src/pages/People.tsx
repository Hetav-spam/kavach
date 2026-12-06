import { useCallback, useEffect, useState, type FormEvent } from "react";
import { KeyRound, Mail, Plus, UserCheck, UserX } from "lucide-react";
import { api, ApiError, type Account, type Employee } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { Modal } from "../components/Modal";
import { useToast } from "../components/Toast";
import { formatDate } from "../format";
import { SkeletonRows } from "../components/Skeleton";
import { PROTECTED_VIEWING } from "../protect";

const EMPTY_USER = { username: "", name: "", role: "employee", department: "", employee_id: "", email: "", temporary_password: "" };

/** Admin: employees (document owners) and the accounts that sign in. */
export function People() {
  const { user, refreshConfig, config } = useAuth();
  const toast = useToast();
  const [users, setUsers] = useState<Account[] | null>(null);
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [roles, setRoles] = useState<string[]>([]);
  const [emp, setEmp] = useState<Employee>({ employee_id: "", name: "", department: "" });
  const [nu, setNu] = useState(EMPTY_USER);
  const [reset, setReset] = useState<Account | null>(null);
  const [tempPw, setTempPw] = useState("");
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      const [u, e, r] = await Promise.all([api.users(), api.employees(), api.roleNames()]);
      setUsers(u); setEmployees(e); setRoles(r);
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
      setEmp({ employee_id: "", name: "", department: "" });
      void refreshConfig();
    }
  };

  const addUser = async (e: FormEvent) => {
    e.preventDefault();
    const body = { ...nu, username: nu.username.trim().toLowerCase(), employee_id: nu.employee_id || null, email: nu.email.trim() || null };
    if (await run(() => api.createUser(body), `Account ${body.username} created. Share the temporary password privately.`)) {
      setNu(EMPTY_USER);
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
      <PageHeader title="People" subtitle="Employees own documents. Accounts sign in. New accounts get a temporary password they must change." />
      {error && <div className="callout callout-bad">{error}</div>}

      <div className="card setting-row">
        <div>
          <h3>Employee uploads</h3>
          <p className="muted small">
            {config?.employee_upload
              ? "Allowed: employees can submit documents (ID, bank proof) to their own record only. They are marked self-submitted, and HR for their department sees them."
              : "Not allowed: only HR and admins can upload. Turn this on to let employees submit documents to their own record."}
          </p>
        </div>
        <div className="seg" role="radiogroup" aria-label="Employee uploads">
          {[true, false].map((on) => (
            <button key={String(on)} type="button" role="radio" aria-checked={!!config?.employee_upload === on}
              className={`seg-btn${!!config?.employee_upload === on ? " is-on" : ""}`}
              onClick={() => {
                if (!!config?.employee_upload === on) return;
                void run(() => api.setEmployeeUpload(on), on ? "Employees can now upload to their own record" : "Employee uploads switched off")
                  .then(() => refreshConfig());
              }}>
              {on ? "Allowed" : "Not allowed"}
            </button>
          ))}
        </div>
      </div>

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
                      <select className="input" value={u.role} disabled={u.username === user?.username}
                        onChange={(e) => void run(() => api.updateUser(u.username, { role: e.target.value }), `${u.username} is now ${e.target.value}`)}>
                        {roles.map((r) => <option key={r} value={r}>{r}</option>)}
                      </select>
                    </td>
                    <td>{u.department}</td>
                    <td className="small">
                      {!u.active ? "Deactivated" : u.locked_until && new Date(u.locked_until) > new Date() ? `Locked until ${formatDate(u.locked_until)}`
                        : u.must_change_password ? "Temporary password" : "Active"}
                    </td>
                    <td className="right">
                      <button className="btn btn-sm btn-ghost" onClick={() => setEmail(u)}><Mail size={14} /> Email</button>
                      <button className="btn btn-sm btn-ghost" onClick={() => { setReset(u); setTempPw(""); }}><KeyRound size={14} /> Reset</button>
                      {u.username !== user?.username && (u.active ? (
                        <button className="btn btn-sm btn-ghost" onClick={() => void run(() => api.updateUser(u.username, { active: false }), `${u.username} deactivated`)}><UserX size={14} /> Deactivate</button>
                      ) : (
                        <button className="btn btn-sm btn-ghost" onClick={() => void run(() => api.updateUser(u.username, { active: true }), `${u.username} reactivated`)}><UserCheck size={14} /> Reactivate</button>
                      ))}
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
          <label className="field"><span>Employee (optional for admins)</span>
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
                {roles.map((r) => <option key={r} value={r}>{r}</option>)}
              </select>
            </label>
          </div>
          <label className="field"><span>Department</span>
            <input className="input" value={nu.department} onChange={(e) => setNu({ ...nu, department: e.target.value })} required minLength={2} />
          </label>
          <label className="field"><span>Work email{config?.features.email_otp ? "" : " (optional)"}</span>
            <input className="input" type="email" value={nu.email} onChange={(e) => setNu({ ...nu, email: e.target.value })} required={!!config?.features.email_otp} maxLength={254} autoComplete="off" />
          </label>
          <label className="field"><span>Temporary password (at least 10 characters)</span>
            <input className="input" value={nu.temporary_password} onChange={(e) => setNu({ ...nu, temporary_password: e.target.value })} required minLength={10} autoComplete="off" />
          </label>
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
                <input className="input" value={emp.department} onChange={(e) => setEmp({ ...emp, department: e.target.value })} required minLength={2} />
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
