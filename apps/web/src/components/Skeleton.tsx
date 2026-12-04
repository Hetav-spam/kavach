/** Skeleton rows for a loading list (design system: lists load with skeletons, not spinners). */
export function SkeletonRows({ rows = 5, label = "Loading" }: { rows?: number; label?: string }) {
  return (
    <div className="skeleton-rows" role="status" aria-label={label}>
      {Array.from({ length: rows }, (_, i) => (
        <div className="skeleton-row" key={i}>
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
