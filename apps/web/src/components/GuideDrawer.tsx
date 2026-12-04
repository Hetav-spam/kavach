import { useEffect, useRef, useState, type ReactNode } from "react";
import { ArrowLeft, BookOpen, ChevronRight, Compass, Keyboard, Lock, ScanText, ShieldCheck, Users, X } from "lucide-react";
import { useAuth } from "../auth";
import { replayTour } from "../guide";
import { focusGuideButton } from "./Guide";
import { useProgress } from "./Progress";
import { Milestones, SetupChecklist, Streak } from "./ProgressViews";

interface Article {
  id: string;
  title: string;
  icon: ReactNode;
  body: ReactNode;
}

/** "How Kavach works": short articles written from the real system (design: GuideDrawer). */
function useArticles(): Article[] {
  const { config, user } = useAuth();
  const scope = user?.search_scope === "all" ? "every department" : user?.search_scope === "dept" ? `the ${user.department ?? "your"} department` : "your own files";
  return [
    {
      id: "protected", title: "How your files are protected", icon: <Lock />,
      body: (
        <>
          <p>Every file is encrypted before it is written to disk, with its own key.</p>
          <ul>
            <li><b>Contents:</b> {config?.file_cipher ?? "AES-256-GCM"}. A changed byte fails the GCM tag check, so tampering is detected on open.</li>
            <li><b>Key wrap:</b> {config?.key_wrap ?? "ML-KEM-768 + X25519"}. Each file key is wrapped with a post-quantum and a classical key, so both would have to be broken.</li>
            <li><b>Master key:</b> kept in the server's secrets folder, outside the database and outside the code.</li>
          </ul>
          <p>Downloads are decrypted on the server for the signed-in user only{config?.features.watermark ? ", and PDFs are stamped with their name" : ""}.</p>
        </>
      ),
    },
    {
      id: "who", title: "Who can see what", icon: <Users />,
      body: (
        <>
          <p>One gate checks every request: your role decides which files you can open and search.</p>
          <ul>
            <li><b>Admin:</b> every department, plus people, roles and the audit log.</li>
            <li><b>HR:</b> the files of their own department, upload and the audit log.</li>
            <li><b>Employee:</b> only their own files{config?.features.access_view ? ", and who opened them" : ""}.</li>
          </ul>
          <p>You are signed in as <b>{user?.role === "hr" ? "HR" : user?.role}</b>, so search covers {scope}. A refused request is recorded too.</p>
        </>
      ),
    },
    {
      id: "scans", title: "Searching scanned documents", icon: <ScanText />,
      body: (
        <>
          <p>At upload, Kavach reads the text of PDFs and Word files, and runs OCR on scans and photos. The text is indexed, then the file is encrypted.</p>
          <p>Search shows highlighted snippets from the matching page, only from files you are allowed to open. Every search is logged with its query.</p>
        </>
      ),
    },
    {
      id: "proof", title: "Proving nothing was changed", icon: <ShieldCheck />,
      body: (
        <>
          <p>The audit log is a hash chain: each entry stores the SHA3-256 hash of the one before it, and the database refuses edits and deletes.</p>
          <ul>
            <li><b>Verify chain</b> re-checks every link. One edited row breaks it at that entry.</li>
            <li><b>Seal checkpoint</b> signs the chain head with ML-DSA-65, so a later check can prove the log as it was then.</li>
          </ul>
        </>
      ),
    },
    {
      id: "keys", title: "Keyboard shortcuts", icon: <Keyboard />,
      body: (
        <ul>
          <li><kbd>/</kbd> Search</li>
          <li><kbd>U</kbd> Upload</li>
          <li><kbd>?</kbd> Open or close the Guide</li>
          <li><kbd>Esc</kbd> Close the Guide, a dialog or the tour</li>
        </ul>
      ),
    },
  ];
}

/** The help centre beside the page: checklist, tour, articles, milestones (no scrim on desktop). */
export function GuideDrawer({ onClose }: { onClose: () => void }) {
  const { user } = useAuth();
  const { progress } = useProgress();
  const articles = useArticles();
  const [open, setOpen] = useState<Article | null>(null);
  const box = useRef<HTMLDivElement>(null);

  useEffect(() => {
    box.current?.focus();
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        onClose();
        focusGuideButton();
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [onClose]);

  if (!user) return null;
  const close = () => {
    onClose();
    focusGuideButton();
  };

  return (
    <div className="kv-drawer-wrap">
      <div className="kv-drawer" role="dialog" aria-labelledby="guide-title" tabIndex={-1} ref={box}>
        <div className="kv-drawer-head">
          {open && (
            <button className="icon-btn" onClick={() => setOpen(null)} aria-label="Back to the Guide"><ArrowLeft size={18} /></button>
          )}
          <h2 id="guide-title">{open ? open.title : "Guide"}</h2>
          <button className="icon-btn" onClick={close} aria-label="Close the Guide"><X size={18} /></button>
        </div>
        <div className="kv-drawer-body">
          {open ? (
            <article className="kv-article">{open.body}</article>
          ) : (
            <>
              {progress ? <SetupChecklist progress={progress} /> : <div className="kv-skel kv-skel--title" aria-hidden="true" />}
              <section className="kv-drawer-sec">
                <h3>Tour</h3>
                <button className="kv-topic" onClick={() => { onClose(); replayTour(user.username); }}>
                  <Compass /> Take the tour again <ChevronRight className="kv-meta" />
                </button>
              </section>
              <section className="kv-drawer-sec">
                <h3>How Kavach works</h3>
                {articles.map((a) => (
                  <button key={a.id} className="kv-topic" onClick={() => setOpen(a)}>
                    {a.icon} {a.title} <ChevronRight className="kv-meta" />
                  </button>
                ))}
              </section>
              {progress && progress.milestones.length > 0 && (
                <section className="kv-drawer-sec">
                  <h3>Milestones</h3>
                  {progress.streak && <Streak streak={progress.streak} />}
                  <Milestones items={progress.milestones} />
                </section>
              )}
              <p className="small muted"><BookOpen size={14} aria-hidden="true" /> Progress is checked by the server from the audit log, so it is the same on every device.</p>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
