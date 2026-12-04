export function formatBytes(n: number): string {
  if (!Number.isFinite(n) || n < 0) return "–";
  if (n < 1024) return `${n} B`;
  const units = ["KB", "MB", "GB"];
  let v = n / 1024;
  let i = 0;
  while (v >= 1024 && i < units.length - 1) {
    v /= 1024;
    i++;
  }
  return `${v.toFixed(v < 10 ? 1 : 0)} ${units[i]}`;
}

export function formatDate(iso: string | null | undefined, withTime = false): string {
  if (!iso) return "–";
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return withTime
    ? d.toLocaleString(undefined, { dateStyle: "medium", timeStyle: "short" })
    : d.toLocaleDateString(undefined, { dateStyle: "medium" });
}

/** Turn a hex string into classic hexdump lines: "00000000  a1 b2 ...  |..ascii..|" */
export function hexDump(hex: string, width = 16): string {
  const clean = hex.replace(/[^0-9a-f]/gi, "");
  const bytes: number[] = [];
  for (let i = 0; i + 1 < clean.length; i += 2) bytes.push(parseInt(clean.slice(i, i + 2), 16));
  const lines: string[] = [];
  for (let off = 0; off < bytes.length; off += width) {
    const row = bytes.slice(off, off + width);
    const hexPart = row.map((b) => b.toString(16).padStart(2, "0")).join(" ").padEnd(width * 3 - 1, " ");
    const ascii = row.map((b) => (b >= 0x20 && b < 0x7f ? String.fromCharCode(b) : ".")).join("");
    lines.push(`${off.toString(16).padStart(8, "0")}  ${hexPart}  |${ascii}|`);
  }
  return lines.join("\n");
}

export const scopeLabel: Record<string, string> = { own: "own", dept: "department", all: "all" };

export const sourceLabel = (s: string): string =>
  s === "ollama" ? "AI" : s === "manual" ? "manual" : s === "fallback" ? "fallback" : "auto";

export function shortHash(h: string | null | undefined, n = 10): string {
  return h ? `${h.slice(0, n)}…` : "–";
}

/** Split a filename into chunks that may wrap: after "_" / "-" and before ".", so "offer_EMP0142.scan.pdf" never breaks mid-word. */
export function filenameParts(name: string): string[] {
  return name.split(/(?<=[_-])|(?=\.)/).filter(Boolean);
}

/** 24-hour "10:42", as the design system asks. */
export function formatTime(d: Date): string {
  return d.toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit" });
}
