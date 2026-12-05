import { useCallback, useEffect, useMemo, useState, type FormEvent } from "react";
import { Plus } from "lucide-react";
import { api, type Role, type SearchScope } from "../api";
import { PageHeader } from "../components/Layout";
import { useToast } from "../components/Toast";
import { scopeLabel } from "../format";
import { SkeletonRows } from "../components/Skeleton";

export function Roles() {
  const toast = useToast();
  const [roles, setRoles] = useState<Role[] | null>(null);
  const [name, setName] = useState("");
  const [scope, setScope] = useState<SearchScope>("own");
  const [perms, setPerms] = useState<string[]>([]);
  const [busy, setBusy] = useState(false);

  const load = useCallback(async () => {
    try {
      setRoles(await api.roles());
    } catch {
      setRoles((r) => r ?? []);
    }
  }, []);
  useEffect(() => {
    void load();
  }, [load]);

  const allPerms = useMemo(() => [...new Set((roles ?? []).flatMap((r) => r.permissions))].sort(), [roles]);

  const toggle = (p: string) => setPerms((ps) => (ps.includes(p) ? ps.filter((x) => x !== p) : [...ps, p]));

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    if (!name.trim()) return;
    setBusy(true);
    try {
      await api.createRole({ name: name.trim(), search_scope: scope, permissions: perms });
      toast.success(`Role "${name.trim()}" created`);
      setName("");
      setPerms([]);
      void load();
    } catch {
      /* toast */
    } finally {
      setBusy(false);
    }
  };

  return (
    <>
      <PageHeader title="Roles" subtitle="Permissions are checked on every API request by one gate." />
      <div className="grid-2 grid-wide-left">
        <div className="card">
          {roles === null ? (
            <SkeletonRows label="Loading roles" />
          ) : (
            <div className="table-wrap">
              <table className="table">
                <thead><tr><th>Role</th><th>Search scope</th><th>Permissions</th></tr></thead>
                <tbody>
                  {roles.map((r) => (
                    <tr key={r.name}>
                      <td className="strong">{r.name}</td>
                      <td>{scopeLabel[r.search_scope] ?? r.search_scope}</td>
                      <td>{r.permissions.map((p) => <span key={p} className="chip mono">{p}</span>)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
        <form className="card stack" onSubmit={submit}>
          <h3>Add role</h3>
          <label className="field">
            <span>Name</span>
            <input className="input" value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g. auditor" required />
          </label>
          <label className="field">
            <span>Search scope</span>
            <select className="input" value={scope} onChange={(e) => setScope(e.target.value as SearchScope)}>
              <option value="own">own (only their documents)</option>
              <option value="dept">department</option>
              <option value="all">all</option>
            </select>
          </label>
          <fieldset className="field">
            <span>Permissions</span>
            <div className="checks">
              {allPerms.map((p) => (
                <label key={p} className="check">
                  <input type="checkbox" checked={perms.includes(p)} onChange={() => toggle(p)} />
                  <span className="mono small">{p}</span>
                </label>
              ))}
              {allPerms.length === 0 && <span className="muted small">No permissions found in existing roles.</span>}
            </div>
          </fieldset>
          <button className="btn btn-primary" disabled={busy || !name.trim()}><Plus size={16} /> Create role</button>
        </form>
      </div>
    </>
  );
}
