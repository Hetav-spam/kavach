import { useCallback, useEffect, useState } from "react";
import { ApiError } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { SkeletonRows } from "../components/Skeleton";
import { useToast } from "../components/Toast";
import { saveBlob } from "../components/download";
import { formatDate } from "../format";
import { ops, type DataRequest, type ExperimentResult, type SalesLead, type SupportTicket, type UsageSummary } from "../ops";

type Tab = "usage" | "experiments" | "support" | "sales" | "data";

/** Admin: usage, A/B tests, help tickets, sales leads and data requests. Tabs appear only for features that are on. */
export function Insights() {
  const { config } = useAuth();
  const f = config?.features;
  const tabs: [Tab, string][] = ([
    f?.analytics && ["usage", "Usage"],
    f?.data_requests && ["data", "Data requests"],
    f?.support && ["support", "Help tickets"],
    f?.experiments && ["experiments", "A/B tests"],
    f?.contact_sales && ["sales", "Sales leads"],
  ] as const).filter(Boolean) as [Tab, string][];
  const [tab, setTab] = useState<Tab | null>(tabs[0]?.[0] ?? null);
  return (
    <>
      <PageHeader title="Insights" subtitle="How Kavach is used here, and requests that need an admin." />
      {tabs.length > 1 && (
        <div className="seg" role="tablist" aria-label="Insights" style={{ marginBottom: 16 }}>
          {tabs.map(([id, label]) => (
            <button key={id} role="tab" aria-selected={tab === id} className={`seg-btn${tab === id ? " is-on" : ""}`} onClick={() => setTab(id)}>{label}</button>
          ))}
        </div>
      )}
      {tab === "usage" && <Usage />}
      {tab === "experiments" && <Experiments />}
      {tab === "support" && <Tickets />}
      {tab === "sales" && <Leads />}
      {tab === "data" && <DataRequestsAdmin />}
    </>
  );
}

function useLoad<T>(fn: () => Promise<T>): [T | null, () => void] {
  const [data, setData] = useState<T | null>(null);
  const load = useCallback(() => { fn().then(setData, () => setData((d) => d)); }, [fn]);
  useEffect(load, [load]);
  return [data, load];
}

function Usage() {
  const [days, setDays] = useState(30);
  const fetcher = useCallback(() => ops.usage(days), [days]);
  const [u] = useLoad<UsageSummary>(fetcher);
  if (!u) return <div className="card"><SkeletonRows label="Loading usage" /></div>;
  const peak = Math.max(1, ...u.daily.map((d) => d.people));
  return (
    <div className="stack">
      <div className="card stack">
        <div style={{ display: "flex", justifyContent: "space-between", flexWrap: "wrap", gap: 8 }}>
          <h3>Active people per day</h3>
          <div className="seg" role="radiogroup" aria-label="Period">
            {[7, 30, 90].map((d) => (
              <button key={d} role="radio" aria-checked={days === d} className={`seg-btn${days === d ? " is-on" : ""}`} onClick={() => setDays(d)}>{d} days</button>
            ))}
          </div>
        </div>
        <p className="muted small">{u.people} people, {u.events} actions in {u.days} days. People are counted with a one-way code, never by name.</p>
        <div style={{ display: "flex", alignItems: "flex-end", gap: 3, height: 120 }} aria-label="Active people per day">
          {u.daily.map((d) => (
            <div key={d.day} title={`${d.day}: ${d.people} people, ${d.events} actions`}
              style={{ flex: 1, minWidth: 4, maxWidth: 28, height: `${Math.max(4, (d.people / peak) * 100)}%`, background: "var(--primary)", borderRadius: 2 }} />
          ))}
          {u.daily.length === 0 && <p className="muted">No activity yet.</p>}
        </div>
      </div>
      <div className="grid-2">
        <SimpleTable title="Most used screens" head={["Screen", "Views", "People"]} rows={u.screens.map((s) => [s.screen || "-", s.views, s.people])} />
        <SimpleTable title="Most used actions" head={["Action", "Times", "People"]} rows={u.top_actions.map((a) => [a.name, a.count, a.people])} />
      </div>
      <SimpleTable title="By role" head={["Role", "Actions", "People"]} rows={u.roles.map((r) => [r.role, r.events, r.people])} />
    </div>
  );
}

function SimpleTable({ title, head, rows }: { title: string; head: string[]; rows: (string | number)[][] }) {
  return (
    <div className="card">
      <h3>{title}</h3>
      {rows.length === 0 ? <p className="muted">Nothing yet.</p> : (
        <div className="table-wrap">
          <table className="table table-compact">
            <thead><tr>{head.map((h, i) => <th key={h} className={i ? "right" : undefined}>{h}</th>)}</tr></thead>
            <tbody>{rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j} className={j ? "right" : "mono small"}>{c}</td>)}</tr>)}</tbody>
          </table>
        </div>
      )}
    </div>
  );
}

function Experiments() {
  const [list] = useLoad<ExperimentResult[]>(ops.experiments);
  if (!list) return <div className="card"><SkeletonRows label="Loading tests" /></div>;
  if (!list.length) return <div className="card"><p className="muted">No A/B test has data yet. Tests run on the public website.</p></div>;
  return (
    <div className="stack">
      {list.map((x) => (
        <div className="card" key={x.experiment}>
          <h3 className="mono">{x.experiment}</h3>
          <p className="muted small">
            {x.winner ? `Variant ${x.winner.toUpperCase()} converts better than A (p < ${x.alpha}).`
              : `No winner yet: needs ${x.min_views} views per variant and p < ${x.alpha}.`}
          </p>
          <SimpleTable title="" head={["Variant", "Visitors", "Conversions", "Rate", "p vs A"]}
            rows={x.variants.map((v) => [v.variant.toUpperCase(), v.views, v.conversions, `${(v.rate * 100).toFixed(1)}%`, v.p_value ?? "-"])} />
        </div>
      ))}
    </div>
  );
}

function Tickets() {
  const [list] = useLoad<SupportTicket[]>(ops.tickets);
  return (
    <SimpleTable title="Help tickets sent to Harkeswanen" head={["Reference", "Kind", "Subject", "From", "Sent"]}
      rows={(list ?? []).map((t) => [t.ref, t.kind, t.subject, t.username, formatDate(t.ts, true)])} />
  );
}

function Leads() {
  const [list] = useLoad<SalesLead[]>(ops.leads);
  return (
    <SimpleTable title="Website sales leads" head={["Company", "Employees", "Plan", "Contact", "Received"]}
      rows={(list ?? []).map((l) => [l.company, l.employees, l.plan, `${l.name} · ${l.email}`, formatDate(l.ts, true)])} />
  );
}

function DataRequestsAdmin() {
  const toast = useToast();
  const [list, reload] = useLoad<DataRequest[]>(ops.dataRequests);
  const [busy, setBusy] = useState<number | null>(null);

  const act = async (r: DataRequest, fn: () => Promise<unknown>, ok: string) => {
    setBusy(r.id);
    try {
      await fn();
      toast.success(ok);
      reload();
    } catch (e) {
      toast.error(e instanceof ApiError ? e.message : "Could not complete the request.");
    } finally {
      setBusy(null);
    }
  };
  const exportZip = (r: DataRequest) => act(r, async () => saveBlob(await ops.exportZip(r.employee_id), `kavach-export-${r.employee_id}.zip`), "Export downloaded. Send it to the employee securely.");
  const erase = (r: DataRequest) => {
    const typed = prompt(`Erasing ${r.employee_id} shreds all their documents and closes their accounts. It cannot be undone. Check legal retention (payroll, tax) first.\n\nType the employee ID to confirm:`);
    if (typed !== null) void act(r, () => ops.erase(r.employee_id, typed), `${r.employee_id} erased`);
  };
  const reject = (r: DataRequest) => {
    const reason = prompt("Why is this request rejected? The employee sees this reason.");
    if (reason && reason.trim().length >= 3) void act(r, () => ops.rejectData(r.id, reason.trim()), "Request rejected");
  };

  if (!list) return <div className="card"><SkeletonRows label="Loading requests" /></div>;
  return (
    <div className="card">
      <h3>Data requests</h3>
      <p className="muted small">Exports are stamped "data export" and every action is in the audit log. The audit log itself is kept after an erasure: it is the company's legal record.</p>
      {list.length === 0 ? <p className="muted">No requests.</p> : (
        <div className="table-wrap">
          <table className="table">
            <thead><tr><th>Employee</th><th>Request</th><th>Status</th><th>Asked</th><th className="right">Actions</th></tr></thead>
            <tbody>
              {list.map((r) => (
                <tr key={r.id}>
                  <td><strong>{r.employee_name ?? r.employee_id}</strong><div className="muted small mono">{r.employee_id}</div></td>
                  <td>{r.kind === "export" ? "Copy of data" : "Erasure"}{r.note && <div className="muted small">{r.note}</div>}</td>
                  <td className="small">{r.status}{r.reason && <div className="muted">{r.reason}</div>}</td>
                  <td className="small">{formatDate(r.created_at)}</td>
                  <td className="right">
                    {r.status === "pending" && (
                      <span className="row-actions">
                        {r.kind === "export"
                          ? <button className="btn btn-sm" disabled={busy === r.id} onClick={() => void exportZip(r)}>Download export</button>
                          : <button className="btn btn-sm btn-danger" disabled={busy === r.id} onClick={() => erase(r)}>Erase</button>}
                        <button className="btn btn-sm btn-ghost" disabled={busy === r.id} onClick={() => reject(r)}>Reject</button>
                      </span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
