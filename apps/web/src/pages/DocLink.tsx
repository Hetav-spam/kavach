import { useEffect, useState } from "react";
import { ArrowLeft, FileX2, ShieldX } from "lucide-react";
import { api, ApiError, type KDocument } from "../api";
import { useAuth } from "../auth";
import { DocumentViewer } from "../components/DocumentViewer";
import { docIdFromHash, navigate } from "../router";

type State =
  | { kind: "loading" }
  | { kind: "open"; doc: KDocument }
  | { kind: "refused"; status: number; message: string };

/**
 * A direct file link (#/doc/<id>). The list is already filtered by the server; a link to anything outside it is
 * still sent to the server, so the server refuses it (403/404) and writes the denied row to the audit log.
 */
export function DocLink() {
  const { user } = useAuth();
  const [id, setId] = useState(() => docIdFromHash(location.hash) ?? "");
  const [state, setState] = useState<State>({ kind: "loading" });

  useEffect(() => {
    const onChange = () => setId(docIdFromHash(location.hash) ?? "");
    window.addEventListener("hashchange", onChange);
    return () => window.removeEventListener("hashchange", onChange);
  }, []);

  useEffect(() => {
    let cancelled = false;
    setState({ kind: "loading" });
    (async () => {
      try {
        const doc = (await api.documents()).find((d) => d.id === id);
        if (doc) {
          if (!cancelled) setState({ kind: "open", doc }); // the viewer's request writes the "view, allowed" row
          return;
        }
        await api.fileBlob(id, "view", { silent: true }); // expected to be refused; the server logs the attempt
        if (!cancelled) setState({ kind: "refused", status: 0, message: "This link could not be opened." });
      } catch (err) {
        if (cancelled) return;
        const status = err instanceof ApiError ? err.status : 0;
        setState({ kind: "refused", status, message: err instanceof Error ? err.message : "This link could not be opened." });
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [id]);

  if (state.kind === "loading") {
    return <div className="card"><div className="viewer-msg"><span className="spinner" /> Checking your access…</div></div>;
  }
  if (state.kind === "open") {
    return <DocumentViewer doc={state.doc} onClose={() => navigate("documents")} />;
  }

  const forbidden = state.status === 403;
  const missing = state.status === 404;
  return (
    <div className="card refusal" role="alert">
      <div className="refusal-icon">{missing ? <FileX2 size={40} /> : <ShieldX size={40} />}</div>
      <h2>{forbidden ? "Access refused" : missing ? "No such document" : "This link could not be opened"}</h2>
      <p>
        {forbidden
          ? `This file belongs to someone outside what your role (${user?.role_label ?? user?.role ?? "–"}) is allowed to open.`
          : missing
            ? "No document in the vault has this link. It may have been deleted, or the link was changed."
            : state.message}
      </p>
      {(forbidden || missing) && (
        <p className="muted small">
          Vaqard wrote this attempt to the audit log: who you are, which link, when, and that it was denied.
        </p>
      )}
      <p className="mono small muted">Link: #/doc/{id}</p>
      <button className="btn btn-primary" onClick={() => navigate("documents")}>
        <ArrowLeft size={16} /> Back to my documents
      </button>
    </div>
  );
}
