/**
 * "How Kavach works": the articles shown in the Guide drawer and on the website's Help page (one source, so they
 * never drift). Plain data written from the real system: every algorithm named here is in apps/api/kavach/crypto.py
 * or audit.py. Inline `code` and **bold** are the only markup.
 */
export interface Article {
  id: "protected" | "who" | "scans" | "proof" | "keys";
  title: string;
  intro: string;
  points?: string[];
  outro?: string;
}

export const ARTICLES: Article[] = [
  {
    id: "protected",
    title: "How your files are protected",
    intro: "Every file is encrypted before it is written to disk, with its own key.",
    points: [
      "**Contents:** AES-256-GCM with a fresh key and nonce per file. A changed byte fails the GCM tag check, so tampering is detected when the file is opened.",
      "**Key wrap:** ML-KEM-768 + X25519. Each file key is sealed with a post-quantum and a classical key exchange, so both would have to be broken.",
      "**Master key:** kept in the server's secrets folder (a Docker secret), outside the database, the logs and the code.",
    ],
    outro: "Downloads are decrypted on the server for the signed-in user only, and every download is recorded.",
  },
  {
    id: "who",
    title: "Who can see what",
    intro: "One gate on the server checks every request: your role decides which files you can open and search.",
    points: [
      "**Admin:** every department, plus people, roles and the audit log.",
      "**HR:** the files of their own department, upload and type changes.",
      "**Employee:** only their own files, and who opened them.",
    ],
    outro: "Search results and counts never include files you can't open, and a refused request is recorded too.",
  },
  {
    id: "scans",
    title: "Searching scanned documents",
    intro: "At upload, Kavach reads the text of PDFs and Word files, and runs Tesseract OCR on scans and phone photos. The text is indexed, then the file is encrypted.",
    outro: "Search shows highlighted snippets, only from files you are allowed to open. Every search is logged with its query.",
  },
  {
    id: "proof",
    title: "Proving nothing was changed",
    intro: "The audit log is a hash chain: each entry stores the SHA3-256 hash of the one before it, and the database refuses edits and deletes.",
    points: [
      "**Verify chain** re-checks every link. One edited row breaks the chain at that entry.",
      "**Seal checkpoint** signs the chain head with ML-DSA-65, so a later check can prove what the log looked like then.",
    ],
  },
  {
    id: "keys",
    title: "Keyboard shortcuts",
    intro: "In the dashboard:",
    points: ["`/` Search", "`U` Upload", "`?` Open or close the Guide", "`Esc` Close the Guide, a dialog or the tour"],
  },
];

/** Splits a line into text, **bold** and `code` runs, for React and for the static site alike. */
export function runs(line: string): { kind: "text" | "bold" | "code"; text: string }[] {
  return line
    .split(/(\*\*[^*]+\*\*|`[^`]+`)/)
    .filter(Boolean)
    .map((part) =>
      part.startsWith("**") ? { kind: "bold", text: part.slice(2, -2) } : part.startsWith("`") ? { kind: "code", text: part.slice(1, -1) } : { kind: "text", text: part },
    );
}
