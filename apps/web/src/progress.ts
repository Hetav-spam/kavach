/**
 * What changed since the user last looked at their progress (Invaq's celebrate.ts pattern, calmer).
 * The server decides what is done; this only decides which toast or card to show, once.
 */
import type { Milestone, Progress, ProgressTask } from "./api";

export type Card = { kind: "milestone"; milestone: Milestone } | { kind: "complete" };

export interface ProgressNews {
  steps: ProgressTask[];
  milestones: Milestone[];
  /** At most one card: the checklist just completed, or the user's first milestone. */
  card: Card | null;
  seen: string[];
}

const doneIds = (p: Progress) => [
  ...p.tasks.filter((t) => t.done).map((t) => `task:${t.id}`),
  ...p.milestones.filter((m) => m.done).map((m) => `ms:${m.id}`),
];

export function progressNews(seen: string[] | null, p: Progress): ProgressNews {
  const now = doneIds(p);
  // First load on this device: whatever is already done was done before; nothing to celebrate.
  if (seen === null) return { steps: [], milestones: [], card: null, seen: now };
  const old = new Set(seen);
  const steps = p.tasks.filter((t) => t.done && !old.has(`task:${t.id}`));
  const milestones = p.milestones.filter((m) => m.done && !old.has(`ms:${m.id}`));
  const hadMilestone = seen.some((id) => id.startsWith("ms:"));
  const card: Card | null =
    steps.length > 0 && p.done === p.total
      ? { kind: "complete" }
      : milestones.length > 0 && !hadMilestone
        ? { kind: "milestone", milestone: milestones[0] }
        : null;
  return { steps, milestones, card, seen: [...new Set([...seen, ...now])] };
}

/** The task to do next: the first one not done. */
export const nextTask = (p: Progress): ProgressTask | undefined => p.tasks.find((t) => !t.done);

/** The failing check worth the most points, for the vault-health sentence. */
export const nextCheck = (p: Progress) =>
  p.health?.checks.filter((c) => !c.ok).sort((a, b) => b.points - a.points)[0];
