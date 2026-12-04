import type { ReactNode } from "react";
import { BadgeCheck, ClipboardList, Contact, Eye, FileStack, LogOut, Search, ShieldCheck, Tags, Trash2, Upload, UserCog, Users } from "lucide-react";
import { useAuth } from "../auth";
import type { Route } from "../router";
import { Wordmark } from "./Logo";
import { RoleBadge } from "./Badges";

export interface NavItem {
  route: Route;
  label: string;
  icon: ReactNode;
}

/** Pages the current user can use, in nav order. */
export function useNav(): NavItem[] {
  const { can, config, user } = useAuth();
  const f = config?.features;
  const isAdmin = user?.role === "admin";
  const items: (NavItem | false)[] = [
    { route: "documents", label: "Documents", icon: <FileStack size={18} /> },
    can("doc.upload") && { route: "upload", label: "Upload", icon: <Upload size={18} /> },
    { route: "search", label: "Search", icon: <Search size={18} /> },
    !!f?.access_view && !!user?.employee_id && { route: "access", label: "Who opened my files", icon: <Eye size={18} /> },
    can("audit.read") && { route: "audit", label: "Audit log", icon: <ClipboardList size={18} /> },
    !!f?.proofs_page && can("audit.read") && { route: "proofs", label: "Security proofs", icon: <BadgeCheck size={18} /> },
    can("admin.manage") && { route: "people", label: "People", icon: <Contact size={18} /> },
    !!f?.two_person_delete && isAdmin && { route: "deletions", label: "Deletions", icon: <Trash2 size={18} /> },
    !!f?.roles_ui && isAdmin && { route: "roles", label: "Roles", icon: <Users size={18} /> },
    !!f?.types_ui && isAdmin && { route: "types", label: "Doc types", icon: <Tags size={18} /> },
    { route: "account", label: "Account", icon: <UserCog size={18} /> },
  ];
  return items.filter((x): x is NavItem => !!x);
}

export function Layout({ route, children }: { route: Route; children: ReactNode }) {
  const { user, logout, config } = useAuth();
  const nav = useNav();
  if (!user) return null;

  return (
    <div className="shell">
      <aside className="sidebar">
        <div className="sidebar-brand">
          <Wordmark size={30} />
          <span className="tagline">Encrypted HR vault</span>
        </div>
        <nav>
          {nav.map((n) => (
            <a key={n.route} href={`#/${n.route}`} className={`nav-link ${route === n.route ? "active" : ""}`}>
              {n.icon}
              {n.label}
            </a>
          ))}
        </nav>
        <div className="sidebar-foot">
          <ShieldCheck size={16} />
          <span>
            AES-256-GCM · {config?.key_wrap ?? "ML-KEM-768 + X25519"}
            {config?.version && <><br />v{config.version}</>}
          </span>
        </div>
      </aside>
      <div className="main">
        <header className="topbar">
          <div className="topbar-user">
            <div className="avatar">{(user.name || user.username).slice(0, 1).toUpperCase()}</div>
            <div>
              <div className="user-name">
                {user.name || user.username} <RoleBadge role={user.role} />
              </div>
              <div className="muted small">
                {user.username}
                {user.department && <> · {user.department}</>}
                {user.employee_id && <> · {user.employee_id}</>}
              </div>
            </div>
          </div>
          <button className="btn btn-ghost" onClick={logout}>
            <LogOut size={16} /> Log out
          </button>
        </header>
        <main className="content">{children}</main>
      </div>
    </div>
  );
}

export function PageHeader({ title, subtitle, actions }: { title: string; subtitle?: ReactNode; actions?: ReactNode }) {
  return (
    <div className="page-header">
      <div>
        <h1>{title}</h1>
        {subtitle && <p className="muted">{subtitle}</p>}
      </div>
      {actions && <div className="page-actions">{actions}</div>}
    </div>
  );
}
