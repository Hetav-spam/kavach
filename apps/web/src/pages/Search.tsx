import { useEffect, useState, type FormEvent } from "react";
import { FileSearch, Search as SearchIcon, ShieldCheck } from "lucide-react";
import { api, type KDocument, type SearchResponse } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { ScanBadge, TypeBadge } from "../components/Badges";
import { DocumentViewer } from "../components/DocumentViewer";
import { sanitizeSnippet } from "../sanitize";
import { scopeLabel } from "../format";

const EXAMPLES = ["relocation bonus", "\"notice period\"", "salary revision", "passport"];

export function Search() {
  const { user } = useAuth();
  const [q, setQ] = useState(() => new URLSearchParams(location.hash.split("?")[1] ?? "").get("q") ?? "");
  const [res, setRes] = useState<SearchResponse | null>(null);
  const [busy, setBusy] = useState(false);
  const [docCount, setDocCount] = useState<number | null>(null);
  const [viewing, setViewing] = useState<KDocument | null>(null);

  useEffect(() => {
    api.documents().then((d) => setDocCount(d.length), () => setDocCount(null));
    if (q) void run(q); // opened from the top-bar search
  }, []);

  const run = async (query: string) => {
    const term = query.trim();
    if (!term) return;
    setBusy(true);
    try {
      setRes(await api.search(term));
    } catch {
      /* toast shown */
    } finally {
      setBusy(false);
    }
  };

  const submit = (e: FormEvent) => {
    e.preventDefault();
    void run(q);
  };

  const scope = res?.scope ?? user?.search_scope ?? "own";

  return (
    <>
      <PageHeader title="Search" subtitle="Full-text search across OCR’d content. Role filtering happens in the database before ranking." />

      <form className="searchbar" onSubmit={submit}>
        <SearchIcon size={22} />
        <input
          autoFocus
          placeholder='Search inside documents, e.g. relocation bonus or "notice period"'
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
        <button className="btn btn-primary" disabled={busy || !q.trim()}>{busy ? "Searching…" : "Search"}</button>
      </form>

      <p className="scope-line">
        <ShieldCheck size={15} />
        <span>
          Results only come from the {docCount ?? "…"} document{docCount === 1 ? "" : "s"} you can open (
          <strong>{scopeLabel[scope] ?? scope}</strong>). Every search is recorded in the audit log.
        </span>
      </p>

      {!res && (
        <div className="examples">
          <span className="muted small">Try:</span>
          {EXAMPLES.map((ex) => (
            <button key={ex} className="chip chip-btn" onClick={() => { setQ(ex); void run(ex); }}>{ex}</button>
          ))}
        </div>
      )}

      {res && (
        <div className="stack">
          <div className="muted small">
            {res.total} result{res.total === 1 ? "" : "s"} for <strong>{res.query}</strong>
            {res.path && (
              <span className="chip" title={res.reason} style={{ marginLeft: 8 }}>
                {res.path === "rag" ? `High load: RAG${res.cached ? " · cached" : ""}` : "Full-text (FTS5)"}
              </span>
            )}
          </div>
          {res.answer && <div className="card small">{res.answer}</div>}
          {res.results.length === 0 ? (
            <div className="card empty">
              <FileSearch size={36} />
              <h3>No matches for “{res.query}”</h3>
              <p className="small">Try a different word, or check the spelling.</p>
            </div>
          ) : (
            res.results.map((r) => (
              <button key={r.document.id} className="card result" onClick={() => setViewing(r.document)}>
                <div className="result-top">
                  <strong className="result-name">{r.document.filename}</strong>
                  <TypeBadge type={r.document.doc_type} source={r.document.type_source} />
                  <ScanBadge isScan={r.document.is_scan} />
                  <span className="score mono" title="Relevance score">{r.score.toFixed(3)}</span>
                </div>
                <div className="muted small">
                  {r.document.owner_name ?? r.document.owner_employee_id} · {r.document.department}
                </div>
                <p className="snippet" dangerouslySetInnerHTML={{ __html: sanitizeSnippet(r.snippet_html) }} />
              </button>
            ))
          )}
        </div>
      )}

      {viewing && <DocumentViewer doc={viewing} onClose={() => setViewing(null)} />}
    </>
  );
}
