import { useEffect } from "react";
import { useAuth } from "./auth";
import { useRoute, type Route } from "./router";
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
import { Account, ForcedPasswordChange } from "./pages/Account";
import { Setup } from "./pages/Setup";
import { ShieldIcon } from "./components/Logo";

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
  account: Account,
};

export function App() {
  const { user, ready, config } = useAuth();
  const route = useRoute();
  const nav = useNav();
  const allowed = nav.some((n) => n.route === route);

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
  if (!user) return config?.setup_needed ? <Setup /> : <Login />;
  if (user.must_change_password) return <ForcedPasswordChange />;

  const Page = PAGES[allowed ? route : "documents"];
  return (
    <Layout route={allowed ? route : "documents"}>
      <Page key={route} />
    </Layout>
  );
}
