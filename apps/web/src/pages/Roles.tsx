import { Fragment, useCallback, useEffect, useMemo, useState, type FormEvent } from "react";
import { ArrowDown, ArrowUp, Plus, Trash2 } from "lucide-react";
import { api, ApiError, APPROVABLE, approvalNeeds, type Permission, type Role, type SearchScope } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { useToast } from "../components/Toast";
import { SkeletonRows } from "../components/Skeleton";

const SCOPES: [SearchScope, string][] = [["own", "Own documents"], ["dept", "Their department"], ["all", "All departments"]];

/** The company's role ladder (lowest to highest) and which role may do what. Enforced by the server on every request. */
export function Roles() {
  const { can, user } = useAuth();
  const toast = useToast();
  const manage = can("roles.manage");
  const [roles, setRoles] = useState<Role[] | null>(null);
  const [perms, setPerms] = useState<Permission[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [nr, setNr] = useState({ label: "", search_scope: "dept" as SearchScope, below: "", description: "", approvals: [] as string[] });

  const load = useCallback(async () => {
    try {
      const [r, p] = await Promise.all([api.roles(), api.permissions()]);
      setRoles(r);
      setPerms(p);
    } catch {
      setRoles((x) => x ?? []);
    }
  }, []);
  useEffect(() => {
    void load();
  }, [load]);

  const run = async (fn: () => Promise<unknown>, ok: string) => {
    setError(null);
    setBusy(true);
    try {
      await fn();
      toast.success(ok);
      await load();
      return true;
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Something went wrong.");
      return false;
    } finally {
      setBusy(false);
    }
  };

  const groups = useMemo(() => {
    const out = new Map<string, Permission[]>();
    for (const p of perms) out.set(p.group, [...(out.get(p.group) ?? []), p]);
    return [...out.entries()];
  }, [perms]);

  const ladder = roles ?? [];
  const label = (r: Role) => r.label ?? r.name;
  const mine = (p: string) => !!user?.permissions.includes(p);

  const move = (i: number, by: -1 | 1) => {
    const names = ladder.map((r) => r.name);
    [names[i], names[i + by]] = [names[i + by], names[i]];
    void run(() => api.orderRoles(names), `${label(ladder[i])} moved ${by > 0 ? "up" : "down"}`);
  };

  const toggle = (r: Role, p: string) => {
    const has = r.permissions.includes(p);
    const next = has ? r.permissions.filter((x) => x !== p) : [...r.permissions, p];
    void run(() => api.updateRole(r.name, { permissions: next }), `${label(r)}: ${has ? "removed" : "added"} ${p}`);
  };

  const toggleRule = (r: Role, a: string) => {
    const has = (r.approvals ?? []).includes(a);
    const next = has ? (r.approvals ?? []).filter((x) => x !== a) : [...(r.approvals ?? []), a];
    void run(() => api.updateRole(r.name, { approvals: next }), `${label(r)}: ${a} ${has ? "no longer needs" : "now needs"} approval`);
  };
  const myRank = ladder.find((r) => r.name === user?.role)?.rank ?? 0;

  const add = async (e: FormEvent) => {
    e.preventDefault();
    const name = nr.label.trim().toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 30);
    const body = { name: /^[a-z]/.test(name) ? name : `r-${name}`, label: nr.label.trim(), search_scope: nr.search_scope,
      permissions: [...new Set(["doc.read", ...nr.approvals.map(approvalNeeds)])], approvals: nr.approvals, description: nr.description.trim(), ...(nr.below ? { below: nr.below } : {}) };
    if (await run(() => api.createRole(body), `${body.label} added. Tick what it may do in the matrix.`)) {
      setNr({ label: "", search_scope: "dept", below: "", description: "", approvals: [] });
    }
  };

  return (
    <>
      <PageHeader title="Roles and permissions"
        subtitle={manage ? "Your company's ladder, lowest to highest, and what each role may do. Changes apply at once and are audited."
          : "Your company's ladder and what each role may do. You can give people roles below your own level on People."} />
      {error && <div className="callout callout-bad" role="alert">{error}</div>}

      <div className="card">
        <h3>Ladder</h3>
        {roles === null ? <SkeletonRows label="Loading roles" /> : (
          <div className="table-wrap">
            <table className="table">
              <thead><tr><th>Level</th><th>Role</th><th>Sees</th><th>People</th>{manage && <th className="right">Actions</th>}</tr></thead>
              <tbody>
                {ladder.map((r, i) => (
                  <tr key={r.name}>
                    <td className="mono">{i + 1}</td>
                    <td>
                      <strong>{label(r)}</strong>{r.name === user?.role && <span className="chip">you</span>}
                      <div className="muted small">{r.description || <span className="mono">{r.name}</span>}</div>
                    </td>
                    <td>
                      {r.editable ? (
                        <select className="input input-sm" value={r.search_scope} disabled={busy}
                          onChange={(e) => void run(() => api.updateRole(r.name, { search_scope: e.target.value as SearchScope }), `${label(r)} now sees ${e.target.value}`)}>
                          {SCOPES.map(([v, t]) => <option key={v} value={v}>{t}</option>)}
                        </select>
                      ) : SCOPES.find(([v]) => v === r.search_scope)?.[1]}
                    </td>
                    <td>{r.members ?? 0}</td>
                    {manage && (
                      <td className="right nowrap">
                        <button className="btn btn-sm btn-ghost" title="Move down" aria-label={`Move ${label(r)} down`}
                          disabled={busy || i === 0 || !r.editable || !ladder[i - 1].editable || r.name === user?.role} onClick={() => move(i, -1)}><ArrowDown size={14} /></button>
                        <button className="btn btn-sm btn-ghost" title="Move up" aria-label={`Move ${label(r)} up`}
                          disabled={busy || i === ladder.length - 1 || !ladder[i + 1].editable || ladder[i + 1].name === user?.role || r.name === user?.role}
                          onClick={() => move(i, 1)}><ArrowUp size={14} /></button>
                        <button className="btn btn-sm btn-ghost" title="Remove role" aria-label={`Remove ${label(r)}`}
                          disabled={busy || !r.editable || r.name === user?.role || (r.members ?? 0) > 0}
                          onClick={() => window.confirm(`Remove the ${label(r)} role?`) && void run(() => api.deleteRole(r.name), `${label(r)} removed`)}>
                          <Trash2 size={14} /></button>
                      </td>
                    )}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      <div className="card">
        <h3>Who may do what</h3>
        <p className="muted small">
          Company-wide permissions (audit, roles, settings) need a role that sees all departments. You can only give out permissions you hold.
        </p>
        {roles !== null && (
          <div className="table-wrap">
            <table className="table matrix">
              <thead>
                <tr><th>Permission</th>{ladder.map((r) => <th key={r.name} className="center">{label(r)}</th>)}</tr>
              </thead>
              <tbody>
                {groups.map(([group, items]) => (
                  <Fragment key={group}>
                    <tr><th colSpan={ladder.length + 1} className="eyebrow">{group}</th></tr>
                    {items.map((p) => (
                      <tr key={p.name}>
                        <td><span className="mono small">{p.name}</span><div className="muted small">{p.description}</div></td>
                        {ladder.map((r) => {
                          const on = r.permissions.includes(p.name);
                          return (
                            <td key={r.name} className="center">
                              <input type="checkbox" checked={on} aria-label={`${label(r)}: ${p.name}`}
                                disabled={busy || !r.editable || (!on && !mine(p.name))} onChange={() => toggle(r, p.name)} />
                            </td>
                          );
                        })}
                      </tr>
                    ))}
                  </Fragment>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      <div className="card">
        <h3>Needs approval from above</h3>
        <p className="muted small">
          Fixed options per level. When ticked, people at that level must ask first, and someone higher who can do the same
          action in their department approves each time (for example, a clerk's uploads approved by HR or the HOD).
          Only levels below yours can be changed, and only for actions the role is allowed.
        </p>
        {roles !== null && (
          <div className="table-wrap">
            <table className="table matrix">
              <thead><tr><th>Action</th>{ladder.map((r) => <th key={r.name} className="center">{label(r)}</th>)}</tr></thead>
              <tbody>
                {APPROVABLE.map(([a, text]) => (
                  <tr key={a}>
                    <td>{text}<div className="muted small mono">{a}</div></td>
                    {ladder.map((r) => {
                      const held = r.permissions.includes(approvalNeeds(a));
                      return (
                        <td key={r.name} className="center">
                          {held ? (
                            <input type="checkbox" checked={(r.approvals ?? []).includes(a)} aria-label={`${label(r)}: ${a} needs approval`}
                              disabled={busy || !manage || (r.rank ?? 0) >= myRank} onChange={() => toggleRule(r, a)} />
                          ) : <span className="muted">–</span>}
                        </td>
                      );
                    })}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {manage && (
        <form className="card stack" onSubmit={add}>
          <h3>Add a role</h3>
          <div className="grid-2">
            <label className="field"><span>Title</span>
              <input className="input" value={nr.label} onChange={(e) => setNr({ ...nr, label: e.target.value })} required minLength={2} maxLength={60} placeholder="e.g. Senior HR, Director, Auditor" />
            </label>
            <label className="field"><span>Sees</span>
              <select className="input" value={nr.search_scope} onChange={(e) => setNr({ ...nr, search_scope: e.target.value as SearchScope })}>
                {SCOPES.map(([v, t]) => <option key={v} value={v}>{t}</option>)}
              </select>
            </label>
          </div>
          <div className="grid-2">
            <label className="field"><span>Place it just below</span>
              <select className="input" value={nr.below} onChange={(e) => setNr({ ...nr, below: e.target.value })}>
                <option value="">Your own role</option>
                {ladder.filter((r) => r.editable && r.name !== user?.role).map((r) => <option key={r.name} value={r.name}>{label(r)}</option>)}
              </select>
            </label>
            <label className="field"><span>Description (optional)</span>
              <input className="input" value={nr.description} maxLength={200} onChange={(e) => setNr({ ...nr, description: e.target.value })} />
            </label>
          </div>
          <fieldset className="field">
            <span>Needs approval from above for (optional)</span>
            <div className="checks">
              {APPROVABLE.filter(([a]) => mine(approvalNeeds(a)) && (nr.search_scope !== "own" || a !== "doc.upload" && a !== "doc.retype")).map(([a, text]) => (
                <label key={a} className="check">
                  <input type="checkbox" checked={nr.approvals.includes(a)}
                    onChange={() => setNr({ ...nr, approvals: nr.approvals.includes(a) ? nr.approvals.filter((x) => x !== a) : [...nr.approvals, a] })} />
                  <span>{text}</span>
                </label>
              ))}
            </div>
            <small className="muted">Ticking one also gives the role that action. Add more actions in the grid afterwards.</small>
          </fieldset>
          <button className="btn btn-primary" disabled={busy || nr.label.trim().length < 2}><Plus size={16} /> Add role</button>
        </form>
      )}
    </>
  );
}
