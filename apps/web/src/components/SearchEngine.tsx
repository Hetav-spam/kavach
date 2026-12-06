import { useCallback, useEffect, useState } from "react";
import { Cpu, RefreshCw } from "lucide-react";
import { api, type SearchMode, type SearchStatus } from "../api";
import { useToast } from "./Toast";

const MODES: { mode: SearchMode; label: string; hint: string }[] = [
  { mode: "auto", label: "Auto (load decides)", hint: "Full-text normally; RAG when the server is busy" },
  { mode: "always", label: "Always RAG", hint: "Haystack + Gemini for every search, cached" },
  { mode: "off", label: "Full-text only", hint: "Tesseract OCR + FTS5, no AI" },
];

/** Admin control for the load-aware search (VAQARD_FEATURES=rag_search). The mode applies to every user. */
export function SearchEngine({ refreshKey }: { refreshKey: number }) {
  const toast = useToast();
  const [status, setStatus] = useState<SearchStatus | null>(null);
  const [busy, setBusy] = useState(false);

  const load = useCallback(() => {
    api.searchStatus().then(setStatus, () => setStatus(null));
  }, []);

  useEffect(load, [load, refreshKey]);

  const choose = async (mode: SearchMode) => {
    if (busy || status?.mode === mode) return;
    setBusy(true);
    try {
      setStatus(await api.setSearchMode(mode));
      toast.success(`Search engine: ${MODES.find((m) => m.mode === mode)?.label}. Applies to every user; recorded in the audit log.`);
    } catch {
      /* toast shown */
    } finally {
      setBusy(false);
    }
  };

  if (!status) return null;
  const s = status;
  return (
    <section className="card engine" aria-label="Search engine">
      <div className="engine-head">
        <div className="engine-title">
          <Cpu size={18} />
          <strong>Search engine</strong>
          <span className="muted small">admin</span>
        </div>
        <div className="seg" role="radiogroup" aria-label="Search engine mode">
          {MODES.map((m) => (
            <button key={m.mode} type="button" role="radio" aria-checked={s.mode === m.mode} title={m.hint}
              className={`seg-btn${s.mode === m.mode ? " is-on" : ""}`} disabled={busy} onClick={() => void choose(m.mode)}>
              {m.label}
            </button>
          ))}
        </div>
      </div>
      <div className="engine-facts small">
        <span>Next search uses <strong>{s.path_now === "rag" ? "RAG (Haystack + Gemini)" : "Full-text (FTS5)"}</strong></span>
        <span>Load: {s.load.ocr} OCR · {s.load.search} searches (RAG at {s.thresholds.ocr_in_progress} / {s.thresholds.concurrent_searches})</span>
        <span>Gemini {s.gemini ? "connected" : "not configured"}</span>
        <span>Cache: {s.cache}, {Math.round(s.cache_ttl_seconds / 60)} min</span>
        <span>{s.indexed_documents} documents indexed</span>
        <button type="button" className="btn btn-ghost btn-sm" onClick={load} title="Refresh status" aria-label="Refresh status">
          <RefreshCw size={14} />
        </button>
      </div>
    </section>
  );
}
