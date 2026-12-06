/**
 * Website copy and numbers in one place. Every claim names something the product really does today
 * (see docs/FINAL_ROUND_CHANGES.md for what is behind a flag). Sample values come from the fictional sample vault.
 */
import type { IconName } from "./icons";

export const SITE = {
  name: "Kavach",
  /** The company that builds and sells Kavach (owner, 6 Dec 2026). */
  company: "Harkeswanen",
  origin: "https://kavach.vaquah.in",
  tagline: "Encrypted HR document vault with OCR search, role-based access and a tamper-evident audit log.",
  dashboard: "/app",
  signIn: "/app/login",
  sampleCompany: "Orion BPO Services (fictional)",
};

/**
 * Plans: docs/research/pricing-2026-12.md §0. A proposal until the owner approves it: change numbers only here.
 * Prices in rupees per employee per month, excluding GST.
 */
export const PRICING = {
  status: "proposal" as const,
  /** false until the owner approves the numbers: the site then shows plans without prices. */
  published: false,
  platformFee: 2699,
  plans: [
    { id: "starter", name: "Starter", monthly: 39, yearly: 35, seats: "50 to 200 employees", size: "50–200", fit: "For a growing team with one HR desk.", fee: true, server: "1 vCPU, 4 GB", featured: false },
    { id: "business", name: "Business", monthly: 79, yearly: 67, seats: "From 75 employees", size: "75+", fit: "For HR teams across several departments.", fee: true, server: "2 vCPU, 8 GB", featured: true },
    { id: "enterprise", name: "Enterprise", monthly: 129, yearly: 110, seats: "From 300 employees", size: "300+", fit: "For large companies with heavy scanning.", fee: false, server: "4 vCPU, 16 GB", featured: false },
  ],
};

export const rupees = (n: number) => `₹${n.toLocaleString("en-IN")}`;

export interface Feature {
  slug: string;
  icon: IconName;
  title: string;
  /** One line for cards and the mega menu. */
  short: string;
  /** The card paragraph on Home and Features. */
  blurb: string;
  lead: string;
  steps: [string, string][];
  details: string[];
  related: string[];
}

export const FEATURES: Feature[] = [
  {
    slug: "encrypted-storage", icon: "lock", title: "Encrypted storage", short: "AES-256-GCM, a key per file",
    blurb: "PDF, Word, images and scans are encrypted with a per-file AES-256 key. The master key stays in a server secret, never in the database.",
    lead: "Every document is encrypted in memory with its own key before anything is written to disk.",
    steps: [
      ["Fresh key", "A new 256-bit AES key and nonce are made for each file at upload."],
      ["Encrypt in memory", "AES-256-GCM encrypts the bytes; GCM's tag detects any later change."],
      ["Wrap the key", "The file key is sealed with ML-KEM-768 + X25519 under the vault's master key."],
    ],
    details: [
      "The stored file is ciphertext plus its SHA3-256 hash. Admins can inspect the stored bytes to see they are unreadable.",
      "The master key lives in a Docker secret on your server, outside the database, the logs and the code.",
      "Deleting a file removes the ciphertext and its wrapped key, so no copy of the key is left to decrypt a backup.",
    ],
    related: ["roles", "audit-log", "two-person-deletion"],
  },
  {
    slug: "search-inside-scans", icon: "search", title: "Search inside scans", short: "OCR at upload, highlighted hits",
    blurb: "Tesseract OCR reads scanned pages at upload. Search any phrase and see it highlighted, limited to files you are allowed to open.",
    lead: "Find a phrase inside a scanned letter or a phone photo as easily as in a Word file.",
    steps: [
      ["Read the text", "PDFs and Word files give their text layer; scans and photos go through Tesseract OCR."],
      ["Index", "The text goes into a full-text index on your server before the file is encrypted."],
      ["Search", "Results show highlighted snippets, only from files your role can open."],
    ],
    details: [
      "Every search is written to the audit log with its query and the number of results.",
      "Search results and counts never reveal that a file you can't open exists.",
      "Aadhaar and PAN numbers can be masked in the index while the encrypted original stays unchanged.",
    ],
    related: ["document-types", "roles", "encrypted-storage"],
  },
  {
    slug: "document-types", icon: "tags", title: "Automatic document types", short: "Rules first, AI for the rest",
    blurb: "Rules recognise offer letters, payslips and more; an AI model handles the rest. HR can correct a type, and the change is logged.",
    lead: "Each upload is filed as an offer letter, payslip, appraisal or another type without anyone typing it in.",
    steps: [
      ["Rules", "Keyword rules for each document type read the extracted text."],
      ["AI fallback", "If no rule matches and an AI model is configured, it suggests a type; otherwise the type is Other."],
      ["HR confirms", "HR can change the type at any time; the change and who made it are logged."],
    ],
    details: [
      "Admins can add a document type with its keywords from the dashboard, without a code change.",
      "The source of each type (rules, AI, HR) is shown next to it.",
    ],
    related: ["search-inside-scans", "audit-log", "roles"],
  },
  {
    slug: "roles", icon: "users", title: "Role-based access", short: "Employee, HR, admin",
    blurb: "Employees see their own files, HR sees one department, admins see everything. The role is checked on every request.",
    lead: "One gate on the server decides what each person can open, search and download.",
    steps: [
      ["Sign in", "Each person signs in with their own account; sessions can be signed out everywhere."],
      ["Check the role", "Every request passes the same role check on the server, including search and downloads."],
      ["Record it", "Allowed and refused requests both go into the audit log."],
    ],
    details: [
      "Employees can see who opened their own files, and when.",
      "Admins can add a role with its own scope and permissions from the dashboard.",
      "New accounts get a temporary password that must be changed at first sign-in; repeated failures lock the account.",
    ],
    related: ["audit-log", "encrypted-storage", "watermarked-downloads"],
  },
  {
    slug: "audit-log", icon: "scroll", title: "Tamper-evident audit log", short: "SHA3-256 chain, signed checkpoints",
    blurb: "Uploads, views, downloads, searches and type changes go into a SHA3-256 hash chain you can verify in one click.",
    lead: "A log of every action that nobody can quietly edit, and that you can check yourself.",
    steps: [
      ["Chain", "Each entry stores the SHA3-256 hash of the entry before it."],
      ["Verify", "Verify chain recomputes every link; one edited row breaks it at that entry."],
      ["Seal", "A checkpoint signs the chain head with ML-DSA-65 to prove the log later."],
    ],
    details: [
      "The database refuses updates and deletes on the log table.",
      "Security proofs in the dashboard run the tamper and integrity checks live, read-only.",
    ],
    related: ["roles", "two-person-deletion", "encrypted-storage"],
  },
  {
    slug: "watermarked-downloads", icon: "stamp", title: "Watermarked downloads", short: "Name and time on every copy",
    blurb: "Every downloaded copy carries the name of the person who downloaded it and the time.",
    lead: "A downloaded PDF says who took it and when, on every page.",
    steps: [
      ["Download", "The file is decrypted on the server for the signed-in user."],
      ["Stamp", "Each PDF page gets the downloader's name, the time and CONFIDENTIAL; images get a footer band."],
      ["Record", "The audit entry notes that the copy was watermarked."],
    ],
    details: ["A watermark deters and traces leaks; it can't stop a photo of a screen."],
    related: ["audit-log", "roles", "encrypted-storage"],
  },
  {
    slug: "two-person-deletion", icon: "key", title: "Two-person deletion", short: "A second admin approves",
    blurb: "A deletion needs a reason from one person and approval from a different admin before the file is destroyed.",
    lead: "No single account can make an HR document disappear.",
    steps: [
      ["Request", "HR or an admin asks to delete a file and gives a reason."],
      ["Approve", "A different admin approves or rejects it; the requester can't approve their own."],
      ["Shred", "On approval the ciphertext and its wrapped key are destroyed and the action is logged."],
    ],
    details: ["Every request, approval and rejection is in the audit log with the reason."],
    related: ["audit-log", "retention", "encrypted-storage"],
  },
  {
    slug: "retention", icon: "timer", title: "Retention rules", short: "Expiry dates, automatic purge",
    blurb: "Set an expiry date at upload; a daily job destroys expired files and records each purge.",
    lead: "Keep documents only as long as you need them.",
    steps: [
      ["Set a date", "Choose an expiry date when uploading a document."],
      ["Daily check", "A job runs every day; admins can also run it on demand."],
      ["Purge", "Expired files are crypto-shredded and each purge is logged."],
    ],
    details: ["A purged file can't be recovered from a backup, because its key is gone."],
    related: ["two-person-deletion", "audit-log", "encrypted-storage"],
  },
];

export const featureBySlug = (slug: string) => FEATURES.find((f) => f.slug === slug);

export const FAQ: [string, string][] = [
  ["Where are the encryption keys kept?", "Each file has its own AES-256 key. That key is stored only in wrapped form, sealed with ML-KEM-768 + X25519 under the vault's master key. The master key lives in a Docker secret on your server and never enters the database."],
  ["Can HR see every employee's files?", "No. HR staff see only their own department, employees see only their own files, and admins see everything. The server checks the role on every request, and every view is logged."],
  ["What does \"post-quantum\" mean here?", "AES-256 is already considered safe against quantum computers. The part that changes is key exchange and signatures, so Kavach wraps file keys with ML-KEM-768 (paired with X25519) and signs audit checkpoints with ML-DSA-65, both NIST standards."],
  ["Can someone quietly edit the audit log?", "Each entry includes the SHA3-256 hash of the entry before it, so changing or deleting one breaks the chain. Verify chain recomputes every link, and signed checkpoints prove what the log looked like at a point in time."],
  ["Does it work with scanned paper documents?", "Yes. Scans and phone photos are read with Tesseract OCR at upload, so a phrase from inside a scanned letter is searchable straight away."],
  ["Where is our data stored?", "Each company gets its own server with its own master key and backups. Nothing is shared between companies."],
];
