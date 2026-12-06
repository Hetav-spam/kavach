import { useEffect } from "react";
import { useAuth } from "./auth";
import { parseHash, useRoute, type Route } from "./router";
import { Layout, useNav } from "./components/Layout";
import { Login } from "./pages/Login";
import { Documents } from "./pages/Documents";
import { Upload } from "./pages/Upload";
import { Search } from "./pages/Search";
import { Audit } from "./pages/Audit";
import { Deletions } from "./pages/Deletions";
import { Roles } from "./pages/Roles";
import { DocTypes } from "./pages/DocTypes";
import { Proofs } from "./pages/Proofs";
import { AccessHistory } from "./pages/AccessHistory";
import { People } from "./pages/People";
import { Approvals } from "./pages/Approvals";
import { Account, ForcedPasswordChange, ForcedTwoFactor } from "./pages/Account";
import { Setup } from "./pages/Setup";
import { RecoveryKey } from "./pages/RecoveryKey";
import { DocLink } from "./pages/DocLink";
import { Alerts } from "./pages/Alerts";
import { Incidents } from "./pages/Incidents";
import { Trace } from "./pages/Trace";
import { ShieldIcon } from "./components/Logo";
import { HelpDialog } from "./components/HelpDialog";
import { Insights } from "./pages/Insights";
import { SetPassword } from "./pages/SetPassword";
import { startErrorReports, startTracking } from "./ops";

const PAGES: Record<Route, () => React.JSX.Element> = {
  documents: Documents,
  upload: Upload,
  search: Search,
  audit: Audit,
  proofs: Proofs,
  access: AccessHistory,
  deletions: Deletions,
  roles: Roles,
  types: DocTypes,
  people: People,
  approvals: Approvals,
  account: Account,
  alerts: Alerts,
  incidents: Incidents,
  trace: Trace,
  doc: DocLink,
  insights: Insights,
};

export function App() {
  const { user, ready, config } = useAuth();
  const route = useRoute();
  const nav = useNav();
  // A file link (#/doc/<id>) is open to every signed-in role; the server decides per file (403 + audit row).
  const allowed = route === "doc" || nav.some((n) => n.route === route);

  const f = config?.features;
  useEffect(() => (f?.error_reports ? startErrorReports() : undefined), [f?.error_reports]);
  useEffect(() => (user && f?.analytics ? startTracking(() => parseHash(location.hash)) : undefined), [user, f?.analytics]);

  // Deep link to a page this role can't use → fall back to Documents.
  useEffect(() => {
    if (user && !allowed && nav.length) location.hash = "#/documents";
  }, [user, allowed, nav.length]);

  if (!ready) {
    return (
      <div className="boot">
        <ShieldIcon size={48} />
        <span className="spinner" />
      </div>
    );
  }
  // Emailed invite or reset link: works signed out (the link is the proof).
  if (f?.email_invites && /^#\/?set-password/.test(location.hash)) return <SetPassword />;
  if (!user) return config?.setup_needed ? <Setup /> : <Login />;
  if (user.must_change_password) return <ForcedPasswordChange />;
  if (user.totp_required && !user.totp_enabled) return <ForcedTwoFactor />;
  // Right after setup: the first admin must save the company's recovery key before using Kavach.
  if (config?.recovery_key_pending && user.permissions.includes("admin.manage")) return <RecoveryKey />;

  const Page = PAGES[allowed ? route : "documents"];
  return (
    <Layout route={route === "doc" ? "documents" : allowed ? route : "documents"}>
      <Page key={route} />
      {f?.support && <HelpDialog />}
    </Layout>
  );
}
