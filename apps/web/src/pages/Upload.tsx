import { useEffect, useRef, useState, type DragEvent, type FormEvent } from "react";
import { CheckCircle2, CloudUpload, FileUp, Lock, ScanText, Sparkles, X } from "lucide-react";
import { api, type Employee, type UploadRequest, type UploadResult } from "../api";
import { useAuth } from "../auth";
import { PageHeader } from "../components/Layout";
import { TypeBadge } from "../components/Badges";
import { formatBytes, formatDate, sourceLabel } from "../format";
import { UploadRequests } from "../components/UploadRequests";

const ACCEPT = ".pdf,.png,.jpg,.jpeg,.tiff,.tif,.txt,.docx";
const ALLOWED = /\.(pdf|png|jpe?g|tiff?|txt|docx)$/i;
const STEPS = [
  { label: "Detect type", icon: <Sparkles size={16} /> },
  { label: "OCR", icon: <ScanText size={16} /> },
  { label: "Encrypt", icon: <Lock size={16} /> },
  { label: "Stored", icon: <CheckCircle2 size={16} /> },
];

export function Upload() {
  const { can } = useAuth();
  if (!can("doc.upload") && can("upload.request")) {
    // Can ask employees for documents but not upload for them (e.g. a head of department).
    return (
      <>
        <PageHeader title="Upload requests" subtitle="Ask an employee to add a document to their own record." />
        <UploadRequests />
      </>
    );
  }
  return <UploadForm />;
}

function UploadForm() {
  const { config, user, can } = useAuth();
  // Without doc.upload: an employee answering an HR upload request, to their own record only (enforced by the server).
  const selfOnly = !can("doc.upload");
  const [requests, setRequests] = useState<UploadRequest[] | null>(null);
  const [reqId, setReqId] = useState<number | null>(null);
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [file, setFile] = useState<File | null>(null);
  const [owner, setOwner] = useState("");
  const [docType, setDocType] = useState("");
  const [expires, setExpires] = useState("");
  const [dragging, setDragging] = useState(false);
  const [step, setStep] = useState(-1); // -1 idle, 0..3 running, 4 done
  const [result, setResult] = useState<UploadResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);
  const timer = useRef<number | undefined>(undefined);

  useEffect(() => {
    if (selfOnly) {
      setOwner(user?.employee_id ?? "");
      api.uploadRequests().then(
        (rs) => {
          setRequests(rs);
          if (rs.length) setReqId(rs[0].id);
        },
        () => setRequests([]),
      );
      return () => window.clearInterval(timer.current);
    }
    api.employees().then(
      (es) => {
        setEmployees(es);
        if (es.length === 1) setOwner(es[0].employee_id);
      },
      () => setEmployees([]),
    );
    return () => window.clearInterval(timer.current);
  }, []);

  const pick = (f: File | undefined | null) => {
    if (!f) return;
    if (!ALLOWED.test(f.name)) {
      setError("Unsupported file type. Use PDF, PNG, JPG, TIFF, TXT or DOCX.");
      return;
    }
    setError(null);
    setResult(null);
    setStep(-1);
    setFile(f);
  };

  const onDrop = (e: DragEvent) => {
    e.preventDefault();
    setDragging(false);
    pick(e.dataTransfer.files?.[0]);
  };

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    if (!file || !owner) return;
    setError(null);
    setResult(null);
    setStep(0);
    // The API does all stages in one request; advance the indicator while we wait.
    window.clearInterval(timer.current);
    timer.current = window.setInterval(() => setStep((s) => (s < 2 ? s + 1 : s)), 650);

    const form = new FormData();
    form.append("file", file);
    form.append("owner_employee_id", owner);
    if (docType) form.append("doc_type", docType);
    if (selfOnly && reqId) form.append("request_id", String(reqId));
    if (config?.features.retention && expires) form.append("expires_at", expires);
    try {
      const res = await api.upload(form);
      window.clearInterval(timer.current);
      setStep(4);
      setResult(res);
      if (selfOnly) {
        const left = (requests ?? []).filter((r) => r.id !== reqId);
        setRequests(left);
        setReqId(left[0]?.id ?? null);
      }
      setFile(null);
      if (inputRef.current) inputRef.current.value = "";
    } catch (err) {
      window.clearInterval(timer.current);
      setStep(-1);
      setError(err instanceof Error ? err.message : "Upload failed");
    }
  };

  const running = step >= 0 && step < 4;
  const c = result?.classification;
  const request = requests?.find((r) => r.id === reqId);
  const waiting = selfOnly && requests !== null && requests.length === 0 && !result;

  return (
    <>
      <PageHeader title={selfOnly ? "Requested documents" : "Upload"} subtitle={selfOnly
        ? "HR asked you for these documents. Each upload goes to your own record, is encrypted before it is stored, and is marked as submitted by you."
        : "Files are classified, OCR-indexed and encrypted with a fresh per-file key before they touch disk."} />
      {!selfOnly && user?.approvals?.includes("doc.upload") && (
        <div className="callout">Your level needs approval before each upload. <a href="#/approvals?action=doc.upload">Ask on the Approvals page</a>, then upload here once it is approved.</div>
      )}
      {waiting && <div className="card empty"><h3>Nothing requested right now</h3><p className="small">When HR asks you for a document, it appears here.</p></div>}

      {!waiting && <div className="grid-2">
        <form className="card stack" onSubmit={submit}>
          <div
            className={`dropzone ${dragging ? "dragging" : ""} ${file ? "has-file" : ""}`}
            onDragOver={(e) => {
              e.preventDefault();
              setDragging(true);
            }}
            onDragLeave={() => setDragging(false)}
            onDrop={onDrop}
            onClick={() => inputRef.current?.click()}
            role="button"
            tabIndex={0}
            onKeyDown={(e) => (e.key === "Enter" || e.key === " ") && inputRef.current?.click()}
          >
            <input ref={inputRef} type="file" accept={ACCEPT} hidden onChange={(e) => pick(e.target.files?.[0])} />
            {file ? (
              <>
                <FileUp size={34} />
                <strong>{file.name}</strong>
                <span className="muted small">{formatBytes(file.size)}</span>
                <button
                  type="button"
                  className="btn btn-sm btn-ghost"
                  onClick={(e) => {
                    e.stopPropagation();
                    setFile(null);
                    if (inputRef.current) inputRef.current.value = "";
                  }}
                >
                  <X size={14} /> Remove
                </button>
              </>
            ) : (
              <>
                <CloudUpload size={38} />
                <strong>Drop a file here or click to choose</strong>
                <span className="muted small">PDF, PNG, JPG, TIFF, TXT, DOCX</span>
              </>
            )}
          </div>

          {selfOnly ? (
            <>
              <label className="field">
                <span>Request</span>
                <select className="input" value={reqId ?? ""} onChange={(e) => setReqId(Number(e.target.value) || null)} required>
                  {(requests ?? []).map((r) => (
                    <option key={r.id} value={r.id}>{r.doc_type ?? "Any document"} · asked by {r.requested_by} · until {formatDate(r.expires_at)}</option>
                  ))}
                </select>
                {request?.note && <small className="muted">“{request.note}”</small>}
              </label>
              <div className="field">
                <span>Owner</span>
                <div className="input input-static">{user?.name} · {user?.employee_id} (you)</div>
              </div>
            </>
          ) : (
          <label className="field">
            <span>Owner employee</span>
            <select className="input" value={owner} onChange={(e) => setOwner(e.target.value)} required>
              <option value="">Select employee…</option>
              {employees.map((e) => (
                <option key={e.employee_id} value={e.employee_id}>
                  {e.name} · {e.employee_id} · {e.department}
                </option>
              ))}
            </select>
          </label>
          )}

          {!request?.doc_type && <label className="field">
            <span>Document type</span>
            <select className="input" value={docType} onChange={(e) => setDocType(e.target.value)}>
              <option value="">Detect automatically</option>
              {config?.doc_types.map((t) => <option key={t} value={t}>{t}</option>)}
            </select>
          </label>}

          {config?.features.retention && !selfOnly && (
            <label className="field">
              <span>Expires on (optional)</span>
              <input className="input" type="date" value={expires} onChange={(e) => setExpires(e.target.value)} />
            </label>
          )}

          {error && <div className="callout callout-bad">{error}</div>}

          <button className="btn btn-primary btn-block" disabled={!file || !owner || running || (selfOnly && !reqId)}>
            <Lock size={16} /> {running ? "Encrypting…" : "Encrypt & upload"}
          </button>
        </form>

        <div className="stack">
          <div className="card">
            <div className="label">Pipeline</div>
            <ol className="steps">
              {STEPS.map((s, i) => {
                const state = step === 4 || step > i ? "done" : step === i ? "active" : "todo";
                return (
                  <li key={s.label} className={`step step-${state}`}>
                    <span className="step-dot">{state === "active" ? <span className="spinner spinner-sm" /> : s.icon}</span>
                    <span>{s.label}</span>
                  </li>
                );
              })}
            </ol>
          </div>

          {result && (
            <div className="card result-card">
              <div className="result-head">
                <CheckCircle2 size={22} />
                <div>
                  <strong>{result.filename}</strong>
                  <div className="muted small">Stored for {result.owner_name ?? result.owner_employee_id} · {result.department}</div>
                </div>
              </div>
              <dl className="kv">
                <dt>Detected type</dt>
                <dd>
                  <TypeBadge type={c?.doc_type ?? result.doc_type} source={c?.source ?? result.type_source} />
                </dd>
                <dt>Classifier</dt>
                <dd>
                  {sourceLabel(c?.source ?? result.type_source)} ({c?.source ?? result.type_source})
                  {c && <> · confidence {Math.round((c.confidence <= 1 ? c.confidence * 100 : c.confidence))}%</>}
                </dd>
                {c?.matched && c.matched.length > 0 && (
                  <>
                    <dt>Matched</dt>
                    <dd>{c.matched.map((m) => <span key={m} className="chip">{m}</span>)}</dd>
                  </>
                )}
                <dt>OCR</dt>
                <dd>{result.ocr_chars.toLocaleString()} characters indexed{result.is_scan ? " (scanned image)" : ""}</dd>
                {result.masked && (
                  <>
                    <dt>ID masking</dt>
                    <dd>
                      {result.masked.aadhaar + result.masked.pan === 0
                        ? "No Aadhaar or PAN numbers found"
                        : `${result.masked.aadhaar} Aadhaar and ${result.masked.pan} PAN masked in the search index (last 4 kept)`}
                    </dd>
                  </>
                )}
                <dt>Storage</dt>
                <dd className="ok-text"><Lock size={14} /> Encrypted (AES-256-GCM, per-file key)</dd>
                {result.expires_at && (
                  <>
                    <dt>Expires</dt>
                    <dd>{result.expires_at}</dd>
                  </>
                )}
              </dl>
              <a className="btn" href="#/documents">Go to documents</a>
            </div>
          )}
        </div>
      </div>}
      {can("upload.request") && <UploadRequests />}
    </>
  );
}
