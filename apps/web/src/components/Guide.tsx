import { useCallback, useEffect, useLayoutEffect, useRef, useState } from "react";
import { Compass, Lightbulb } from "lucide-react";
import { useAuth } from "../auth";
import { tierOf } from "../api";
import { TIPS, tourSteps, updateGuide, useGuide } from "../guide";
import type { Route } from "../router";

const COACH_W = 340;
const GAP = 14;

/** The first visible element whose data-tour list holds the anchor (top-bar tab on desktop, tab bar on phones). */
function findAnchor(anchor: string): DOMRect | null {
  for (const el of document.querySelectorAll<HTMLElement>(`[data-tour~="${anchor}"]`)) {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < window.innerHeight) return r;
  }
  return null;
}

export const focusGuideButton = () => document.querySelector<HTMLElement>('[data-tour~="btn-guide"]')?.focus();

type Place = { style: React.CSSProperties; arrow?: "top" | "left" | "bottom"; centred?: boolean };

/** Below the target if there is room, else beside it, else above; centred when the target is missing (design: Tour). */
function place(rect: DOMRect | null, h: number): Place {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const w = Math.min(COACH_W, vw - 32);
  if (!rect) return { style: { width: w }, centred: true };
  const cx = rect.left + rect.width / 2;
  const left = Math.max(16, Math.min(cx - w / 2, vw - w - 16));
  const ax = Math.max(16, Math.min(cx - left - 7, w - 30));
  const vars = { "--ax": `${ax}px` } as React.CSSProperties;
  if (vh - rect.bottom - GAP >= h + 16) return { style: { ...vars, width: w, left, top: rect.bottom + GAP }, arrow: "top" };
  if (vw - rect.right - GAP >= w + 16) {
    return { style: { width: w, left: rect.right + GAP, top: Math.max(16, Math.min(rect.top - 14, vh - h - 16)) }, arrow: "left" };
  }
  if (rect.top - GAP >= h + 16) return { style: { ...vars, width: w, left, top: rect.top - GAP - h }, arrow: "bottom" };
  return { style: { width: w }, centred: true };
}

/** First-run spotlight tour over the real controls (design: Tour). Runs once per account per device. */
export function Tour({ routes }: { routes: Route[] }) {
  const { user, config } = useAuth();
  const guide = useGuide(user?.username);
  const steps = user ? tourSteps({ role: tierOf(user), routes, watermark: !!config?.features.watermark }) : [];
  const [i, setI] = useState(0);
  const [rect, setRect] = useState<DOMRect | null>(null);
  const [h, setH] = useState(220);
  const coach = useRef<HTMLDivElement>(null);
  const running = !!user && !guide.tourDone && steps.length > 0;
  const step = steps[Math.min(i, steps.length - 1)];

  const end = useCallback(() => {
    if (user) updateGuide(user.username, { tourDone: true });
    setI(0);
    window.setTimeout(focusGuideButton, 0);
  }, [user]);

  const target = step?.target;
  useLayoutEffect(() => {
    if (!running || !target) return;
    const measure = () => setRect(findAnchor(target));
    measure();
    window.addEventListener("resize", measure);
    window.addEventListener("scroll", measure, true);
    return () => {
      window.removeEventListener("resize", measure);
      window.removeEventListener("scroll", measure, true);
    };
  }, [running, target]);

  useLayoutEffect(() => {
    if (coach.current) setH(coach.current.offsetHeight);
  }, [target, running]);

  useEffect(() => {
    if (!running) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") end();
      if (e.key === "ArrowRight") setI((x) => Math.min(x + 1, steps.length - 1));
      if (e.key === "ArrowLeft") setI((x) => Math.max(x - 1, 0));
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [running, end, steps.length]);

  if (!running || !step) return null;
  const last = i >= steps.length - 1;
  const p = place(rect, h);
  const pad = 4;

  return (
    <div className="tour">
      {rect ? (
        <div className="kv-spot" style={{ left: rect.left - pad, top: rect.top - pad, width: rect.width + pad * 2, height: rect.height + pad * 2 }} />
      ) : (
        <div className="kv-spot" style={{ left: "50%", top: "50%", width: 0, height: 0 }} />
      )}
      <div ref={coach} className={`kv-coach${p.centred ? " centred" : ""}`} data-arrow={p.arrow} style={p.style}
        role="dialog" aria-modal="true" aria-labelledby="tour-title" aria-describedby="tour-body">
        <button className="btn btn-ghost btn-sm kv-coach-skip" onClick={end}>Skip</button>
        <span className="kv-coach-icon" aria-hidden="true"><Compass /></span>
        <span className="kv-coach-step" aria-live="polite">Step {i + 1} of {steps.length}</span>
        <h3 id="tour-title">{step.title}</h3>
        <p id="tour-body">{step.body}</p>
        <div className="kv-coach-foot">
          <div className="kv-dots" aria-hidden="true">
            {steps.map((s, n) => (
              <span key={s.target} className={n < i ? "done" : undefined} aria-current={n === i ? "step" : undefined} />
            ))}
          </div>
          {i > 0 && <button className="btn btn-sm" onClick={() => setI(i - 1)}>Back</button>}
          <button className="btn btn-primary btn-sm" autoFocus onClick={() => (last ? end() : setI(i + 1))}>
            {last ? "Done" : "Next"}
          </button>
        </div>
      </div>
    </div>
  );
}

/** One-time tip per main screen, after the tour; never blocks and is not focused (design: ScreenTip). */
export function ScreenTip({ route }: { route: Route }) {
  const { user } = useAuth();
  const guide = useGuide(user?.username);
  const tip = TIPS[route];
  if (!user || !tip || !guide.tourDone || guide.tips.includes(route)) return null;
  const done = () => updateGuide(user.username, { tips: [...guide.tips, route] });
  return (
    <div className="kv-screentip-wrap">
      <aside className="kv-screentip" role="note" aria-label="Tip">
        <span className="kv-screentip-label"><Lightbulb aria-hidden="true" /> Tip</span>
        <b>{tip.title}</b>
        <p>{tip.body}</p>
        <button className="btn btn-primary btn-sm kv-btn" onClick={done}>Done</button>
      </aside>
    </div>
  );
}
