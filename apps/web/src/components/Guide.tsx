import { useCallback, useEffect, useLayoutEffect, useState } from "react";
import { Lightbulb, X } from "lucide-react";
import { useAuth } from "../auth";
import { TIPS, tourSteps, updateGuide, useGuide } from "../guide";
import type { Route } from "../router";

const NOTE_W = 340;

/** The first visible control marked data-tour=target (top-bar tab on desktop, tab bar on phones). */
function findAnchor(target: string): DOMRect | null {
  for (const el of document.querySelectorAll<HTMLElement>(`[data-tour="${target}"]`)) {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.height > 0) return r;
  }
  return null;
}

/** First-run spotlight tour: dims the page around the real control with a note beside it (Back, Next, Skip). */
export function Tour({ routes }: { routes: Route[] }) {
  const { user, config } = useAuth();
  const guide = useGuide(user?.username);
  const steps = tourSteps({ routes, idMasking: !!config?.features.id_masking });
  const [i, setI] = useState(0);
  const [rect, setRect] = useState<DOMRect | null>(null);
  const running = !!user && !guide.tourDone;
  const step = steps[Math.min(i, steps.length - 1)];

  const end = useCallback(() => {
    if (user) updateGuide(user.username, { tourDone: true });
    setI(0);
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
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const w = Math.min(NOTE_W, vw - 32);
  const pad = 6;
  const hole = rect && { x: rect.left - pad, y: rect.top - pad, w: rect.width + pad * 2, h: rect.height + pad * 2 };
  const below = hole ? vh - (hole.y + hole.h) >= hole.y : true;
  const left = hole ? Math.max(16, Math.min(hole.x + hole.w / 2 - w / 2, vw - w - 16)) : (vw - w) / 2;
  const noteStyle: React.CSSProperties = hole
    ? below
      ? { left, top: hole.y + hole.h + 14, width: w }
      : { left, bottom: vh - hole.y + 14, width: w }
    : { left, top: "50%", transform: "translateY(-50%)", width: w };

  return (
    <div className="tour" role="dialog" aria-modal="true" aria-labelledby="tour-title">
      {hole ? (
        <div className="tour-hole" style={{ left: hole.x, top: hole.y, width: hole.w, height: hole.h }} />
      ) : (
        <div className="tour-scrim" />
      )}
      <div className="tour-note" style={noteStyle}>
        <div className="tour-count mono">{i + 1} / {steps.length}</div>
        <h2 id="tour-title">{step.title}</h2>
        <p>{step.body}</p>
        <div className="tour-actions">
          <button className="btn btn-ghost btn-sm" onClick={end}>Skip</button>
          <span className="grow" />
          {i > 0 && <button className="btn btn-sm" onClick={() => setI(i - 1)}>Back</button>}
          <button className="btn btn-primary btn-sm" autoFocus onClick={() => (last ? end() : setI(i + 1))}>
            {last ? "Done" : "Next"}
          </button>
        </div>
      </div>
    </div>
  );
}

/** A short tip the first time a page opens, after the tour. Never blocks the page. */
export function ScreenTip({ route }: { route: Route }) {
  const { user } = useAuth();
  const guide = useGuide(user?.username);
  const tip = TIPS[route];
  if (!user || !tip || !guide.tourDone || guide.tips.includes(route)) return null;
  const done = () => updateGuide(user.username, { tips: [...guide.tips, route] });
  return (
    <aside className="screen-tip" aria-label="Tip">
      <div className="screen-tip-head">
        <span className="screen-tip-glyph"><Lightbulb size={16} /></span>
        <span className="strong small grow">Tip</span>
        <button className="icon-btn" onClick={done} aria-label="Dismiss tip"><X size={16} /></button>
      </div>
      <h3>{tip.title}</h3>
      <p className="small muted">{tip.body}</p>
      <button className="btn btn-primary btn-sm" onClick={done}>Got it</button>
    </aside>
  );
}
