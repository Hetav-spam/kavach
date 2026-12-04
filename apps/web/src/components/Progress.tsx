import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from "react";
import { Award } from "lucide-react";
import { api, PROGRESS_EVENT, type Progress } from "../api";
import { useAuth } from "../auth";
import { readGuide, updateGuide, useGuide } from "../guide";
import { progressNews, type Card } from "../progress";
import { useToast } from "./Toast";

interface ProgressCtx {
  progress: Progress | null;
  /** Guide flag on and signed in: the guide UI may show. */
  enabled: boolean;
}

const Ctx = createContext<ProgressCtx>({ progress: null, enabled: false });
export const useProgress = () => useContext(Ctx);

/**
 * Loads GET /api/me/progress (KAVACH_FEATURES=guide) and refetches after any request that can tick a task.
 * New steps get a toast, new milestones the shield toast, the first milestone and a finished checklist the card.
 */
export function ProgressProvider({ children }: { children: ReactNode }) {
  const { user, config } = useAuth();
  const toast = useToast();
  const enabled = !!user && !!config?.features.guide;
  const username = user?.username;
  const guide = useGuide(username);
  const [progress, setProgress] = useState<Progress | null>(null);
  const [card, setCard] = useState<Card | null>(null);
  const timer = useRef<number>(0);

  const load = useCallback(async () => {
    if (!enabled || !username) return;
    let p: Progress;
    try {
      p = await api.myProgress();
    } catch {
      return; // the guide is optional: never block the page on it
    }
    setProgress(p);
    const state = readGuide(username);
    if (!state.tourDone) return; // never celebrate during the tour; it is picked up on the next load
    const news = progressNews(state.seen, p);
    updateGuide(username, { seen: news.seen });
    for (const s of news.steps) {
      const done = p.tasks.filter((t) => t.done).length;
      if (news.card?.kind !== "complete") toast.success(`Step done: ${s.label}. ${done} of ${p.total}.`);
    }
    for (const m of news.milestones) {
      if (news.card?.kind !== "milestone" || news.card.milestone.id !== m.id) {
        toast.milestone(`Milestone: ${m.label}. ${p.done} of ${p.total} done.`);
      }
    }
    if (news.card) setCard(news.card);
  }, [enabled, username, toast]);

  useEffect(() => {
    if (!enabled) {
      setProgress(null);
      return;
    }
    void load();
    // Debounced: an upload fires several requests; one refetch is enough.
    const soon = () => {
      window.clearTimeout(timer.current);
      timer.current = window.setTimeout(() => void load(), 400);
    };
    window.addEventListener(PROGRESS_EVENT, soon);
    window.addEventListener("hashchange", soon);
    return () => {
      window.clearTimeout(timer.current);
      window.removeEventListener(PROGRESS_EVENT, soon);
      window.removeEventListener("hashchange", soon);
    };
  }, [enabled, load]);

  // When the tour ends, pick up anything earned while it ran.
  useEffect(() => {
    if (enabled && guide.tourDone) void load();
  }, [enabled, guide.tourDone, load]);

  return (
    <Ctx.Provider value={{ progress, enabled }}>
      {children}
      {card && progress && <Celebration card={card} progress={progress} onClose={() => setCard(null)} />}
    </Ctx.Provider>
  );
}

/** The calm pop-in card: navy, the scale rows rise once behind the badge, no confetti (design: Celebration). */
function Celebration({ card, progress, onClose }: { card: Card; progress: Progress; onClose: () => void }) {
  const btn = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    btn.current?.focus();
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [onClose]);
  const complete = card.kind === "complete";
  const pct = Math.round((progress.done / Math.max(progress.total, 1)) * 100);
  return (
    <div className="kv-celebrate-wrap" onMouseDown={(e) => e.target === e.currentTarget && onClose()}>
      <div className="kv-celebrate" role="dialog" aria-modal="true" aria-labelledby="kv-celebrate-title">
        <span className="kv-milestone-icon" aria-hidden="true"><Award /></span>
        <span className="kv-eyebrow-gold">{complete ? "Setup complete" : "Milestone"}</span>
        <h2 id="kv-celebrate-title">{complete ? "Your vault is set up" : card.milestone.label}</h2>
        <p>
          {complete
            ? `All ${progress.total} steps are done, each one checked by the server against the audit log.`
            : `Earned from a real action in the audit log. ${progress.done} of ${progress.total} setup steps done.`}
        </p>
        <div className="kv-progress" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100}>
          <span style={{ width: `${pct}%` }} />
        </div>
        <button ref={btn} className="btn btn-on-brand" onClick={onClose}>Continue</button>
      </div>
    </div>
  );
}
