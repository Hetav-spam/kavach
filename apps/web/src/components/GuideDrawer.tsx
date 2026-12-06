import { useEffect, useRef, useState, type ReactNode } from "react";
import { ARTICLES, runs, type Article } from "../articles";
import { ArrowLeft, BookOpen, ChevronRight, Compass, Keyboard, Lock, ScanText, ShieldCheck, Users, X } from "lucide-react";
import { useAuth } from "../auth";
import { replayTour } from "../guide";
import { focusGuideButton } from "./Guide";
import { useProgress } from "./Progress";
import { Milestones, SetupChecklist, Streak } from "./ProgressViews";

const ICONS: Record<Article["id"], ReactNode> = {
  protected: <Lock />, who: <Users />, scans: <ScanText />, proof: <ShieldCheck />, keys: <Keyboard />,
};

function Line({ text }: { text: string }) {
  return (
    <>
      {runs(text).map((r, i) => (r.kind === "bold" ? <b key={i}>{r.text}</b> : r.kind === "code" ? <kbd key={i}>{r.text}</kbd> : r.text))}
    </>
  );
}

/** One "How Vaqard works" article (shared with the website's Help page), plus the reader's own scope where it helps. */
function ArticleBody({ a }: { a: Article }) {
  const { user } = useAuth();
  const scope = user?.search_scope === "all" ? "every department" : user?.search_scope === "dept" ? `the ${user.department ?? "your"} department` : "your own files";
  return (
    <article className="kv-article">
      <p><Line text={a.intro} /></p>
      {a.points && <ul>{a.points.map((p) => <li key={p}><Line text={p} /></li>)}</ul>}
      {a.outro && <p><Line text={a.outro} /></p>}
      {a.id === "who" && user && <p>You are signed in as <b>{user.role === "hr" ? "HR" : user.role}</b>, so search covers {scope}.</p>}
    </article>
  );
}

/** The help centre beside the page: checklist, tour, articles, milestones (no scrim on desktop). */
export function GuideDrawer({ onClose }: { onClose: () => void }) {
  const { user } = useAuth();
  const { progress } = useProgress();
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
            <ArticleBody a={open} />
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
                <h3>How Vaqard works</h3>
                {ARTICLES.map((a) => (
                  <button key={a.id} className="kv-topic" onClick={() => setOpen(a)}>
                    {ICONS[a.id]} {a.title} <ChevronRight className="kv-meta" />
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
