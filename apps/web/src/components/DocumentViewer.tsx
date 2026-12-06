import { useEffect, useState } from "react";
import { Download, Lock } from "lucide-react";
import { api, ApiError, type KDocument } from "../api";
import { Modal } from "./Modal";
import { downloadDocument } from "./download";
import { TypeBadge } from "./Badges";
import { CopyLinkButton } from "./CopyLink";
import { formatBytes } from "../format";
import { useAuth } from "../auth";
import { PdfPages } from "./PdfPages";
import { SHIELD_TEXT, useScreenGuard } from "./ScreenGuard";

type Preview =
  | { kind: "loading" }
  | { kind: "pdf" | "image"; url: string; blob: Blob }
  | { kind: "text"; text: string }
  | { kind: "none" }
  | { kind: "error"; message?: string };

function kindOf(mime: string, filename: string): "pdf" | "image" | "text" | "none" {
  const m = mime.toLowerCase();
  const f = filename.toLowerCase();
  if (m === "application/pdf" || f.endsWith(".pdf")) return "pdf";
  if (m.includes("tiff") || f.endsWith(".tif") || f.endsWith(".tiff")) return "none"; // browsers can't render TIFF
  if (m.startsWith("image/") || /\.(png|jpe?g|gif|webp)$/.test(f)) return "image";
  if (m.startsWith("text/") || f.endsWith(".txt")) return "text";
  return "none";
}

export function DocumentViewer({ doc, onClose }: { doc: KDocument; onClose: () => void }) {
  const { can } = useAuth();
  const [preview, setPreview] = useState<Preview>({ kind: "loading" });
  const [busy, setBusy] = useState(false);
  const { guarded, shield } = useScreenGuard(doc.id);

  useEffect(() => {
    let url: string | null = null;
    let cancelled = false;
    (async () => {
      try {
        const blob = await api.fileBlob(doc.id, "view", { silent: true });
        if (cancelled) return;
        const kind = kindOf(blob.type || doc.mime, doc.filename);
        if (kind === "pdf" || kind === "image") {
          // Force the right MIME so the iframe renders a PDF even if the server sent octet-stream.
          const typed = kind === "pdf" ? new Blob([blob], { type: "application/pdf" }) : blob;
          url = URL.createObjectURL(typed);
          setPreview({ kind, url, blob: typed });
        } else if (kind === "text") {
          setPreview({ kind: "text", text: await blob.text() });
        } else {
          setPreview({ kind: "none" });
        }
      } catch (e) {
        // Shown in place (e.g. "open only in the Vaqard app"), not as a generic role toast.
        if (!cancelled) setPreview({ kind: "error", message: e instanceof ApiError && e.status === 403 ? e.message : undefined });
      }
    })();
    return () => {
      cancelled = true;
      if (url) URL.revokeObjectURL(url);
    };
  }, [doc.id, doc.mime, doc.filename]);

  const download = async () => {
    setBusy(true);
    try {
      await downloadDocument(doc);
    } catch {
      /* toast shown */
    } finally {
      setBusy(false);
    }
  };

  return (
    <Modal
      wide
      onClose={onClose}
      title={
        <span className="viewer-title">
          {doc.filename} <TypeBadge type={doc.doc_type} source={doc.type_source} />
        </span>
      }
      footer={
        <>
          <span className="muted small">
            <Lock size={14} /> Decrypted in memory for this view only · {formatBytes(doc.size)} · access audited
          </span>
          <CopyLinkButton id={doc.id} label />
          {can("doc.download") && (
            <button className="btn" onClick={download} disabled={busy}>
              <Download size={16} /> Download
            </button>
          )}
        </>
      }
    >
      <div className={`viewer${shield ? " is-shielded" : ""}`}>
        {shield && <div className="viewer-shield" role="status">{SHIELD_TEXT[shield]}</div>}
        {preview.kind === "loading" && <div className="viewer-msg"><span className="spinner" /> Decrypting…</div>}
        {preview.kind === "pdf" && (guarded ? <PdfPages blob={preview.blob} title={doc.filename} />
          : <iframe title={doc.filename} src={preview.url} />)}
        {preview.kind === "image" && <img src={preview.url} alt={doc.filename} />}
        {preview.kind === "text" && <pre className="viewer-text">{preview.text}</pre>}
        {preview.kind === "none" && (
          <div className="viewer-msg">No inline preview for this file type. Use Download to open it.</div>
        )}
        {preview.kind === "error" && <div className="viewer-msg">{preview.message ?? "Could not open this document."}</div>}
      </div>
    </Modal>
  );
}
