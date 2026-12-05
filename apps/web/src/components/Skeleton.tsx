import { useEffect, useState } from "react";

/** True once `ms` have passed: skeletons wait 300ms so fast responses never flash (design: Skeleton). */
export function useDelayed(ms = 300): boolean {
  const [shown, setShown] = useState(false);
  useEffect(() => {
    const t = window.setTimeout(() => setShown(true), ms);
    return () => window.clearTimeout(t);
  }, [ms]);
  return shown;
}

/** Skeleton rows for a loading list (design system: lists load with skeletons, not spinners). */
export function SkeletonRows({ rows = 5, label = "Loading" }: { rows?: number; label?: string }) {
  const shown = useDelayed();
  return (
    <div className="skeleton-rows" role="status" aria-busy="true" aria-label={label}>
      <span className="kv-sr">{label}</span>
      {shown &&
        Array.from({ length: rows }, (_, i) => (
          <div className="skeleton-row" key={i} aria-hidden="true">
            <span className="skel skel-tile" />
            <span className="skel-lines">
              <span className="skel" style={{ width: `${55 - ((i * 7) % 20)}%` }} />
              <span className="skel skel-short" />
            </span>
            <span className="skel skel-end" />
          </div>
        ))}
    </div>
  );
}
