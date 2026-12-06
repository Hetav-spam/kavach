import { useEffect, useState } from "react";
import { Download, Lock } from "lucide-react";
import { api, type KDocument } from "../api";
import { Modal } from "./Modal";
import { downloadDocument } from "./download";
import { TypeBadge } from "./Badges";
import { CopyLinkButton } from "./CopyLink";
import { formatBytes } from "../format";
import { useAuth } from "../auth";

type Preview =
  | { kind: "loading" }
  | { kind: "pdf" | "image"; url: string }
  | { kind: "text"; text: string }
  | { kind: "none" }
  | { kind: "error" };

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

  useEffect(() => {
    let url: string | null = null;
    let cancelled = false;
    (async () => {
      try {
        const blob = await api.fileBlob(doc.id, "view");
        if (cancelled) return;
        const kind = kindOf(blob.type || doc.mime, doc.filename);
        if (kind === "pdf" || kind === "image") {
          // Force the right MIME so the iframe renders a PDF even if the server sent octet-stream.
          const typed = kind === "pdf" ? new Blob([blob], { type: "application/pdf" }) : blob;
          url = URL.createObjectURL(typed);
          setPreview({ kind, url });
        } else if (kind === "text") {
          setPreview({ kind: "text", text: await blob.text() });
        } else {
          setPreview({ kind: "none" });
        }
      } catch {
        if (!cancelled) setPreview({ kind: "error" });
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
      <div className="viewer">
        {preview.kind === "loading" && <div className="viewer-msg"><span className="spinner" /> Decrypting…</div>}
        {preview.kind === "pdf" && <iframe title={doc.filename} src={preview.url} />}
        {preview.kind === "image" && <img src={preview.url} alt={doc.filename} />}
        {preview.kind === "text" && <pre className="viewer-text">{preview.text}</pre>}
        {preview.kind === "none" && (
          <div className="viewer-msg">No inline preview for this file type. Use Download to open it.</div>
        )}
        {preview.kind === "error" && <div className="viewer-msg">Could not open this document.</div>}
      </div>
    </Modal>
  );
}
