import { useEffect, useState, type FormEvent } from "react";
import { LifeBuoy } from "lucide-react";
import { ApiError } from "../api";
import { ops, type SupportTicket } from "../ops";
import { Modal } from "./Modal";

/** Event that opens the help form from anywhere (account menu, Guide drawer). */
export const HELP_EVENT = "kavach:help";
export const openHelp = () => window.dispatchEvent(new Event(HELP_EVENT));

const KINDS: { id: SupportTicket["kind"]; label: string }[] = [
  { id: "help", label: "Ask a question" },
  { id: "bug", label: "Report a problem" },
  { id: "idea", label: "Suggest an idea" },
];

/** In-app help, bug report and idea form (KAVACH_FEATURES=support). Mounted once by the app shell. */
export function HelpDialog() {
  const [open, setOpen] = useState(false);
  const [kind, setKind] = useState<SupportTicket["kind"]>("help");
  const [subject, setSubject] = useState("");
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [done, setDone] = useState<{ ref: string; emailed: boolean } | null>(null);

  useEffect(() => {
    const show = () => { setOpen(true); setDone(null); setError(null); };
    window.addEventListener(HELP_EVENT, show);
    return () => window.removeEventListener(HELP_EVENT, show);
  }, []);
  if (!open) return null;

  const close = () => setOpen(false);
  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const page = location.hash.replace(/^#\/?/, "").split(/[/?]/)[0];
      setDone(await ops.openTicket({ kind, subject, message, page, client: navigator.userAgent.slice(0, 200) }));
      setSubject(""); setMessage("");
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not send your message.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <Modal title={<><LifeBuoy size={18} /> Help and feedback</>} onClose={close}>
      {done ? (
        <div className="stack">
          <p>Thanks. Your reference is <strong className="mono">{done.ref}</strong>.</p>
          <p className="muted">{done.emailed
            ? "Harkeswanen support replies by email, usually within one working day. A copy went to your account email."
            : "We saved your message but could not email it right now. Your admin can see it under Insights."}</p>
          <button className="btn btn-primary" onClick={close}>Done</button>
        </div>
      ) : (
        <form className="stack" onSubmit={submit}>
          <div className="seg" role="radiogroup" aria-label="What is this about?">
            {KINDS.map((k) => (
              <button key={k.id} type="button" role="radio" aria-checked={kind === k.id}
                className={`seg-btn${kind === k.id ? " is-on" : ""}`} onClick={() => setKind(k.id)}>{k.label}</button>
            ))}
          </div>
          <label className="field"><span>Subject</span>
            <input className="input" value={subject} onChange={(e) => setSubject(e.target.value)} required minLength={3} maxLength={120} />
          </label>
          <label className="field"><span>{kind === "bug" ? "What happened, and what did you expect?" : "Your message"}</span>
            <textarea className="input" rows={6} value={message} onChange={(e) => setMessage(e.target.value)} required minLength={10} maxLength={4000} />
          </label>
          <p className="muted small">Don't paste passwords or full ID numbers. Aadhaar and PAN numbers are masked before sending. We add the page you are on and your browser version.</p>
          {error && <div className="callout callout-bad" role="alert">{error}</div>}
          <button className="btn btn-primary" disabled={busy} data-track="support_send">{busy ? "Sending…" : "Send"}</button>
        </form>
      )}
    </Modal>
  );
}
