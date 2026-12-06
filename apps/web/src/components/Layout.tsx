import { useEffect, useRef, useState, type FormEvent, type ReactNode } from "react";
import { Activity, ChevronDown, Compass, FileStack, LifeBuoy, LogOut, Search, Upload } from "lucide-react";
import { useAuth } from "../auth";
import type { Route } from "../router";
import { Wordmark } from "./Logo";
import { RoleBadge } from "./Badges";
import { ScreenTip, Tour } from "./Guide";
import { GuideDrawer } from "./GuideDrawer";
import { ProgressProvider, useProgress } from "./Progress";
import { openHelp } from "./HelpDialog";

/** Tour anchors (design: Tour) for the nav entries that have one. */
const ANCHOR: Partial<Record<Route, string>> = {
  documents: "nav-documents", search: "nav-search", audit: "nav-audit", proofs: "nav-security", access: "nav-access",
};

export interface NavItem {
  route: Route;
  label: string;
  /** "main" shows as a top-bar tab; "menu" lives in the account menu. */
  place: "main" | "menu";
}

/** Pages the current user can use, in nav order. Never lists a page the role can't open. */
export function useNav(): NavItem[] {
  const { can, config, user } = useAuth();
  const f = config?.features;
  const items: (NavItem | false)[] = [
    { route: "documents", label: "Documents", place: "main" },
    { route: "search", label: "Search", place: "main" },
    // Uploaders and requesters always; anyone else only while HR has an upload request open for them.
    (can("doc.upload") || can("upload.request") || (user?.open_upload_requests ?? 0) > 0) &&
      { route: "upload", label: can("doc.upload") || can("upload.request") ? "Upload" : "Requested documents", place: "main" },
    can("audit.read") && { route: "audit", label: "Audit log", place: "main" },
    !!f?.proofs_page && can("audit.read") && { route: "proofs", label: "Security", place: "main" },
    !!f?.access_view && !!user?.employee_id && { route: "access", label: "Who opened my files", place: "main" },
    can("people.manage") && { route: "people", label: "People", place: "menu" },
    // Anyone whose level has approval rules asks here; anyone holding an approvable action may approve for lower levels.
    (!!user?.approvals?.length || ["doc.upload", "doc.view", "doc.download", "doc.retype"].some(can)) &&
      { route: "approvals", label: "Approvals", place: "menu" },
    !!f?.insider_alerts && can("admin.manage") && { route: "alerts", label: "Alerts and decoys", place: "menu" },
    !!f?.breach_kit && can("admin.manage") && { route: "incidents", label: "Breach kit", place: "menu" },
    !!f?.leak_tracer && can("audit.read") && { route: "trace", label: "Trace a leak", place: "menu" },
    !!f?.two_person_delete && can("doc.delete") && { route: "deletions", label: "Deletion requests", place: "menu" },
    (can("roles.manage") || can("people.manage")) && { route: "roles", label: "Roles and permissions", place: "menu" },
    !!f?.types_ui && can("admin.manage") && { route: "types", label: "Document types", place: "menu" },
    can("admin.manage") && !!(f?.analytics || f?.data_requests || f?.support || f?.experiments || f?.contact_sales)
      && { route: "insights", label: "Insights", place: "menu" },
    { route: "account", label: "Account and sessions", place: "menu" },
  ];
  return items.filter((x): x is NavItem => !!x);
}

const initials = (name: string) =>
  name.split(/\s+/).filter(Boolean).slice(0, 2).map((w) => w[0]).join("").toUpperCase() || "?";

function roleLine(role: string, department?: string | null) {
  return department ? `${role} · ${department}` : role;
}

/** Top-bar search: Enter opens the Search page with the query; "/" focuses it. */
function QuickSearch() {
  const ref = useRef<HTMLInputElement>(null);
  const [q, setQ] = useState("");
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (e.key !== "/" || e.metaKey || e.ctrlKey || t?.closest("input, textarea, select, [contenteditable]")) return;
      e.preventDefault();
      ref.current?.focus();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);
  const submit = (e: FormEvent) => {
    e.preventDefault();
    const term = q.trim();
    if (!term) return;
    location.hash = `#/search?q=${encodeURIComponent(term)}`;
    setQ("");
    ref.current?.blur();
  };
  return (
    <form className="quick-search" role="search" onSubmit={submit}>
      <Search size={16} aria-hidden="true" />
      <input ref={ref} value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search files" aria-label="Search documents" />
      <span className="kbd" aria-hidden="true">/</span>
    </form>
  );
}

function AccountMenu({ route, items, phoneExtra, onGuide }: { route: Route; items: NavItem[]; phoneExtra: NavItem[]; onGuide?: () => void }) {
  const { user, logout, config } = useAuth();
  const [open, setOpen] = useState(false);
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!open) return;
    const close = (e: MouseEvent | KeyboardEvent) => {
      if (e instanceof KeyboardEvent ? e.key === "Escape" : !box.current?.contains(e.target as Node)) setOpen(false);
    };
    document.addEventListener("mousedown", close);
    document.addEventListener("keydown", close);
    return () => {
      document.removeEventListener("mousedown", close);
      document.removeEventListener("keydown", close);
    };
  }, [open]);
  useEffect(() => setOpen(false), [route]);
  if (!user) return null;
  const name = user.name || user.username;
  const admin = items.filter((i) => i.route !== "account");

  return (
    <div className="account" ref={box}>
      <button className="account-btn" data-tour={items.some((i) => i.route === "people") ? "account menu-people" : "account"} aria-haspopup="menu" aria-expanded={open} aria-label={`Account menu: ${name}`} onClick={() => setOpen((o) => !o)}>
        <span className="avatar" aria-hidden="true">{initials(name)}</span>
        <span className="who">
          <b>{name}</b>
          <small>{roleLine(user.role_label ?? user.role, user.department)}</small>
        </span>
        <ChevronDown size={14} className="muted" aria-hidden="true" />
      </button>
      {open && (
        <div className="menu" role="menu">
          <div className="menu-who">
            <span className="strong">{name} <RoleBadge role={user.role_label ?? user.role} /></span>
            <span className="mono small muted">
              {user.username}
              {user.employee_id && <> · {user.employee_id}</>}
            </span>
          </div>
          <hr />
          {phoneExtra.length > 0 && (
            <div className="menu-phone">
              {phoneExtra.map((i) => (
                <a key={i.route} role="menuitem" href={`#/${i.route}`} aria-current={route === i.route ? "page" : undefined}>
                  {i.label}
                </a>
              ))}
              <hr />
            </div>
          )}
          {admin.length > 0 && <div className="menu-label">Administration</div>}
          {admin.map((i) => (
            <a key={i.route} role="menuitem" href={`#/${i.route}`} aria-current={route === i.route ? "page" : undefined}>
              {i.label}
            </a>
          ))}
          {admin.length > 0 && <hr />}
          <a role="menuitem" href="#/account" aria-current={route === "account" ? "page" : undefined}>Account and sessions</a>
          {onGuide && (
            <button role="menuitem" className="phone-only" onClick={() => { onGuide(); setOpen(false); }}>
              <Compass size={16} /> Guide
            </button>
          )}
          {config?.features.support && (
            <button role="menuitem" onClick={() => { openHelp(); setOpen(false); }} data-track="help_open">
              <LifeBuoy size={16} /> Help and feedback
            </button>
          )}
          <button role="menuitem" onClick={logout}>
            <LogOut size={16} /> Sign out
          </button>
          <hr />
          <div className="menu-foot">
            AES-256-GCM · {config?.key_wrap ?? "ML-KEM-768 + X25519"}
            {config?.version && <> · v{config.version}</>}
          </div>
        </div>
      )}
    </div>
  );
}

/** Phone tab bar: Documents, Search, Upload, Activity (audit log, or "who opened my files" for employees). */
function phoneTabs(nav: NavItem[]): [Route, string, ReactNode][] {
  const has = (r: Route) => nav.some((n) => n.route === r);
  const activity: Route | null = has("audit") ? "audit" : has("access") ? "access" : null;
  const tabs: [Route, string, ReactNode][] = [
    ["documents", "Documents", <FileStack key="d" />],
    ["search", "Search", <Search key="s" />],
  ];
  if (has("upload")) tabs.push(["upload", "Upload", <Upload key="u" />]);
  if (activity) tabs.push([activity, "Activity", <Activity key="a" />]);
  return tabs;
}

function TabBar({ route, tabs }: { route: Route; tabs: [Route, string, ReactNode][] }) {
  return (
    <nav className="tabbar" aria-label="Main">
      {tabs.map(([r, label, icon]) => (
        <a key={r} href={`#/${r}`} data-tour={r === "upload" ? "btn-upload" : ANCHOR[r]} aria-current={route === r ? "page" : undefined}>
          {icon}
          {label}
        </a>
      ))}
    </nav>
  );
}

/** Guide button (design: kv-guidebtn): opens the drawer; shows "3/6" until the setup checklist is done. */
function GuideButton({ onClick, open }: { onClick: () => void; open: boolean }) {
  const { progress } = useProgress();
  const left = progress && progress.done < progress.total;
  return (
    <button className="kv-guidebtn" data-tour="btn-guide" aria-expanded={open} aria-keyshortcuts="Shift+?" onClick={onClick}
      aria-label={left ? `Guide, ${progress.done} of ${progress.total} setup steps done` : "Guide"}>
      <LifeBuoy aria-hidden="true" /> <span className="guide-label">Guide</span>
      {left && <span className="kv-count" aria-hidden="true">{progress.done}/{progress.total}</span>}
    </button>
  );
}

export function Layout({ route, children }: { route: Route; children: ReactNode }) {
  return (
    <ProgressProvider>
      <Shell route={route}>{children}</Shell>
    </ProgressProvider>
  );
}

function Shell({ route, children }: { route: Route; children: ReactNode }) {
  const { user } = useAuth();
  const nav = useNav();
  const { enabled: guide } = useProgress();
  const [drawer, setDrawer] = useState(false);
  const canUpload = nav.some((n) => n.route === "upload");
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (e.metaKey || e.ctrlKey || e.altKey || t?.closest("input, textarea, select, [contenteditable]")) return;
      if (guide && e.key === "?") {
        e.preventDefault();
        setDrawer((d) => !d);
      } else if (canUpload && (e.key === "u" || e.key === "U") && !document.querySelector("[aria-modal='true']")) {
        location.hash = "#/upload";
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [guide, canUpload]);
  if (!user) return null;
  const main = nav.filter((n) => n.place === "main");
  const tabs = phoneTabs(nav);
  // On phones, main pages without a tab (e.g. Security) move into the account menu.
  const phoneExtra = main.filter((n) => !tabs.some(([r]) => r === n.route));

  return (
    <div className="shell">
      <div className="stripe" aria-hidden="true"><i /><i /><i /></div>
      <header className="topbar">
        <div className="topbar-inner">
          <a href="#/documents" className="brand-link" aria-label="Vaqard, go to Documents">
            <Wordmark size={28} />
          </a>
          <nav className="topnav" aria-label="Main">
            {main.map((n) => (
              <a key={n.route} href={`#/${n.route}`} data-tour={ANCHOR[n.route]} aria-current={route === n.route ? "page" : undefined}>
                {n.label}
              </a>
            ))}
          </nav>
          <div className="topbar-end">
            {route !== "search" && <QuickSearch />}
            {guide && <GuideButton open={drawer} onClick={() => setDrawer((d) => !d)} />}
            <AccountMenu route={route} items={nav.filter((n) => n.place === "menu")} phoneExtra={phoneExtra}
              onGuide={guide ? () => setDrawer(true) : undefined} />
          </div>
        </div>
      </header>
      <main className="content">{children}</main>
      <TabBar route={route} tabs={tabs} />
      {guide && <Tour routes={nav.map((n) => n.route)} />}
      {guide && !drawer && <ScreenTip route={route} />}
      {guide && drawer && <GuideDrawer onClose={() => setDrawer(false)} />}
    </div>
  );
}

/** Page header: scope eyebrow, one h1, optional subtitle and actions (one primary). */
export function PageHeader({ title, subtitle, actions }: { title: string; subtitle?: ReactNode; actions?: ReactNode }) {
  const { user, config } = useAuth();
  const eyebrow =
    user?.search_scope === "all"
      ? config?.company || "All departments"
      : user?.search_scope === "dept" && user.department
        ? `${user.department} department`
        : user?.name || user?.username;
  return (
    <div className="page-header">
      <div>
        {eyebrow && <div className="eyebrow">{eyebrow}</div>}
        <h1>{title}</h1>
        {subtitle && <p>{subtitle}</p>}
      </div>
      {actions && <div className="page-actions">{actions}</div>}
    </div>
  );
}
