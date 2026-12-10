/**
 * Website copy and numbers in one place. Every claim names something the product really does today
 * (see docs/FINAL_ROUND_CHANGES.md for what is behind a flag). Sample values come from the fictional sample vault.
 */
import type { IconName } from "./icons";

export const SITE = {
  name: "Vaqard",
  /** The company that builds and sells Vaqard (owner, 6 Dec 2026). */
  company: "Harkeswanen",
  origin: "https://vaqard.vaquah.in",
  tagline: "Encrypted HR document vault with OCR search, role-based access and a tamper-evident audit log.",
  dashboard: "/app",
  signIn: "/app/login",
  sampleCompany: "Orion BPO Services (fictional)",
};

/**
 * Plans: docs/PRICING.md (model: docs/research/costing/oracle_per_install.py). One rule for every plan (owner, 10 Dec 2026):
 * `monthly` / `yearly` is the base price per month for the first `min` employees, server included; `extra` / `extraYearly`
 * is the price per month for each employee above that. Rupees, excluding GST. Ranges touch and never overlap. Change
 * numbers only here and in control-plane/control/pricing.py. `id` matches the control-plane plan keys and the contact
 * form (`small` = Starter, `starter` = Basic).
 */
export const PRICING = {
  status: "proposal" as const,
  /** Approved by the owner: prices are shown. false hides them again. */
  published: true,
  plans: [
    { id: "small", name: "Starter", monthly: 4799, yearly: 4319, extra: 59, extraYearly: 53, min: 10, seats: "Up to 49 employees", size: "Up to 49", fit: "Under 50 employees? No worries, we've got you covered.", server: "1 core, 4 GB", featured: false },
    { id: "starter", name: "Basic", monthly: 7199, yearly: 6335, extra: 49, extraYearly: 43, min: 50, seats: "50 to 149 employees", size: "50–149", fit: "For a growing team with one HR desk.", server: "1 core, 4 GB", featured: false },
    { id: "business", name: "Business", monthly: 12099, yearly: 10405, extra: 39, extraYearly: 33, min: 150, seats: "150 to 499 employees", size: "150–499", fit: "For HR teams across several departments.", server: "2 cores, 8 GB", featured: true },
    { id: "enterprise", name: "Enterprise", monthly: 59999, yearly: 50399, extra: 69, extraYearly: 57, min: 500, seats: "500 to 1,499 employees", size: "500–1,499", fit: "For large companies with heavy scanning.", server: "4 cores, 16 GB, always on", featured: false },
    { id: "enterprise_plus", name: "Enterprise Plus", monthly: 214999, yearly: 176299, extra: 79, extraYearly: 64, min: 1500, seats: "1,500 to 10,000 employees", size: "1,500–10,000", fit: "For very large companies that need a standby server.", server: "8 cores, 32 GB + standby, 99.9% SLA", featured: false },
  ],
};

export const rupees = (n: number) => `₹${n.toLocaleString("en-IN")}`;

/**
 * Country price bands, as Invaq (owner, 10 Dec 2026). India pays the rupee prices above; every other country pays US
 * dollars: the India price ÷ FX × its band's factor, rounded up to a .99 / 9 / 99 price point, and yearly takes the
 * plan's discount off that. Countries not listed pay band A. Same rule as control-plane/control/pricing.py.
 */
export const FX = 88;
export const BANDS = {
  A: { factor: 2.5, label: "US, UK, Europe, Australia, Singapore, UAE, Japan", countries: "US CA GB IE DE AT CH SE NO DK FI IS BE NL LU FR AU NZ SG AE JP" },
  B: { factor: 1.75, label: "Spain, Italy, Portugal, Poland, Korea, Saudi Arabia and more", countries: "ES IT PT PL CZ GR KR SA IL CL" },
  C: { factor: 1.25, label: "Brazil, Mexico, Turkey, South Africa, South-East Asia and more", countries: "BR MX CO AR TR ZA ID MY TH PH VN RO" },
  D: { factor: 1.0, label: "Pakistan, Bangladesh, Sri Lanka, Nepal, Nigeria, Kenya, Egypt", countries: "PK BD LK NP NG KE EG" },
} as const;
export type Band = keyof typeof BANDS;
export const bandForCountry = (code: string): Band =>
  (Object.keys(BANDS) as Band[]).find((b) => BANDS[b].countries.split(" ").includes(code.toUpperCase())) ?? "A";

/** US cents for a rupee price in a band, rounded up (never down) to x.x9 under $20, x9 under $1,000, else x99. */
export const usdCents = (inr: number, band: Band) => {
  const d = (inr / FX) * BANDS[band].factor;
  if (d < 20) return Math.ceil((Math.ceil(+(d * 100).toFixed(6)) + 1) / 10) * 10 - 1;
  const step = d < 1000 ? 10 : 100;
  return (Math.ceil((Math.ceil(+d.toFixed(6)) + 1) / step) * step - 1) * 100;
};
/** Take pct off, rounded down to whole dollars (to the cent under $20). */
const offCents = (c: number, pct: number) => (c < 2000 ? Math.floor((c * (100 - pct)) / 100) : Math.floor((c * (100 - pct)) / 10000) * 100);
export const dollars = (cents: number) => `$${cents >= 2000 ? (cents / 100).toLocaleString("en-US") : (cents / 100).toFixed(2)}`;
/** A plan's prices in a band: monthly / yearly base and extra employee, as display strings. */
export const bandPrices = (p: (typeof PRICING.plans)[number], band: Band, off: number) => {
  const m = usdCents(p.monthly, band), x = usdCents(p.extra, band);
  return { monthly: dollars(m), yearly: dollars(offCents(m, off)), extra: dollars(x), extraYearly: dollars(offCents(x, off)) };
};

/** Yearly discount off the monthly price, rounded down so the site never claims more than the real saving. */
export const yearlyOff = (p: { monthly: number; yearly: number }) => Math.floor(((p.monthly - p.yearly) / p.monthly) * 100);
export const maxYearlyOff = () => Math.max(...PRICING.plans.map(yearlyOff));
export const minYearlyOff = () => Math.min(...PRICING.plans.map(yearlyOff));

/**
 * Buy now: the control plane's sign-up and Razorpay checkout (control-plane/, ADR 0017). `live` stays false until
 * cp.vaqard.vaquah.in answers (OWNER_BABY_STEPS B5, RAZORPAY_SETUP.md step 24); until then the buttons say
 * "Get started" and open the contact form with the plan chosen, so no button leads to a dead page.
 */
export const CHECKOUT = {
  origin: "https://cp.vaqard.vaquah.in",
  live: false,
};

export const buyHref = (plan: string, cycle: "monthly" | "yearly") =>
  CHECKOUT.live ? `${CHECKOUT.origin}/signup?plan=${plan}&cycle=${cycle}` : `/contact?plan=${plan}`;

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
    slug: "roles", icon: "users", title: "Your roles, your rules", short: "Role ladder, permission matrix, approvals",
    blurb: "Each company defines its own roles and what each may do. Employees see their own files, HR their department, and the server checks every request.",
    lead: "Your company sets the role ladder and the permissions. One gate on the server enforces them on every request.",
    steps: [
      ["Define", "Set your role ladder (for example Employee, Clerk, HR, Head of department, Director) and tick what each may do: view, download, upload, retype, delete, read or export the audit log, manage people."],
      ["Approve", "Any action can need approval from someone ranked higher, each time, for a role or a single person."],
      ["Enforce and record", "Every request passes the same check on the server; allowed and refused requests both go into the audit log."],
    ],
    details: [
      "There is no built-in admin. Nobody can change their own role, grant a permission they lack or edit a role above theirs.",
      "Employees upload only when HR sends them a request for their own record.",
      "Employees can see who opened their own files, and when.",
      "Repeated failed sign-ins lock the account, and a code is emailed when someone signs in from a new browser.",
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
    slug: "watermarked-downloads", icon: "stamp", title: "Watermark on every copy", short: "Who and when, on every view and download",
    blurb: "Every view and download carries the name of the person and the time. It is always on, and a file that can't be stamped isn't sent.",
    lead: "Any copy that leaves the vault says who took it and when.",
    steps: [
      ["Open or download", "The file is decrypted on the server for the signed-in user."],
      ["Stamp", "PDF, image, Word and text copies get the person's name, the time and CONFIDENTIAL."],
      ["Trace", "Optionally, each copy also gets its own trace code, so a leaked copy leads back to the exact access in the audit log."],
    ],
    details: [
      "The watermark can't be switched off.",
      "A watermark deters and traces leaks; it can't stop a photo of a screen. The native apps also block screenshots where the platform allows it.",
    ],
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
  {
    slug: "recovery-key", icon: "key", title: "Your key, only yours", short: "A one-time Recovery Kit",
    blurb: "Your company's master key is made on your own server and handed to you once as a Recovery Kit. Harkeswanen never holds a copy.",
    lead: "Only your company can unlock your vault, so only your company holds the key.",
    steps: [
      ["Made on your server", "The master key is created on your server at first start. The file keys and the post-quantum keys that seal them are derived from it."],
      ["Download once", "Right after setup, the first admin chooses a passphrase, downloads the Recovery Kit locked with it, and types back its last 8 characters to confirm. The file alone is useless to anyone who finds it."],
      ["Never shown again", "After that, Vaqard never shows or exports the key again. Every download attempt is logged."],
    ],
    details: [
      "Neither Harkeswanen nor anyone at Vaqard can see, reset or replace your key. Without it and your server, encrypted documents can't be recovered.",
      "You can split the key between several people, for example 3 of 5 directors, so no single person can lose or misuse it.",
      "Store it offline: a sealed printout in a safe and an encrypted USB drive or password manager.",
    ],
    related: ["encrypted-storage", "audit-log", "insider-alerts"],
  },
  {
    slug: "insider-alerts", icon: "shield", title: "Insider alerts", short: "Decoy files and unusual access",
    blurb: "Plant decoy files nobody should open, and get alerted to bulk access, refusal bursts, after-hours use and pay-file sweeps.",
    lead: "Most HR leaks come from inside. Vaqard watches the audit log for the patterns that come first.",
    steps: [
      ["Plant decoys", "Admins add decoy files. Opening one raises a high alert; one showing up in a search raises a medium alert."],
      ["Watch the log", "Rules look for bulk access, many refusals, after-hours use and sweeps through pay files."],
      ["Alert", "Admins get an email without file names, and every alert and acknowledgement is logged."],
    ],
    details: ["The rules read the audit log after each entry is written, so the log itself is unchanged."],
    related: ["audit-log", "breach-kit", "watermarked-downloads"],
  },
  {
    slug: "breach-kit", icon: "timer", title: "72-hour breach kit", short: "Timeline and draft notices",
    blurb: "If something goes wrong, build the incident timeline from the audit log and draft the DPDP Board and CERT-In notices in minutes.",
    lead: "India gives a company 72 hours to report a personal data breach, and CERT-In 6 hours. Vaqard does the groundwork.",
    steps: [
      ["Open an incident", "Pick the time window; Vaqard builds the timeline, affected files and people, and checks the audit chain."],
      ["Deadlines", "The 72-hour and 6-hour deadlines are shown from the moment the incident was noticed."],
      ["Draft notices", "Download a Word kit: Board intimation, 72-hour report, CERT-In fields and a notice for each affected person."],
    ],
    details: ["The kit is a draft for your company to review and send; your company stays the Data Fiduciary."],
    related: ["insider-alerts", "audit-log", "roles"],
  },
];

export const featureBySlug = (slug: string) => FEATURES.find((f) => f.slug === slug);

export const FAQ: [string, string][] = [
  ["Where are the encryption keys kept?", "Each file has its own AES-256 key. That key is stored only in wrapped form, sealed with ML-KEM-768 + X25519 under your vault's master key. The master key is made on your server, never enters the database, and is handed to you once as a Recovery Kit."],
  ["Can Harkeswanen read our files?", "No. Your master key is created on your own server and given only to you. Harkeswanen keeps no copy, so it can't open, reset or recover your documents. Keep the Recovery Kit safe."],
  ["Can HR see every employee's files?", "No. By default HR sees only their own department and employees only their own files. Your company sets the roles and permissions, the server checks them on every request, and every view is logged."],
  ["What does \"post-quantum\" mean here?", "AES-256 is already considered safe against quantum computers. The part that changes is key exchange and signatures, so Vaqard wraps file keys with ML-KEM-768 (paired with X25519) and signs audit checkpoints with ML-DSA-65, both NIST standards."],
  ["Can someone quietly edit the audit log?", "Each entry includes the SHA3-256 hash of the entry before it, so changing or deleting one breaks the chain. Verify chain recomputes every link, and signed checkpoints prove what the log looked like at a point in time."],
  ["Does it work with scanned paper documents?", "Yes. Scans and phone photos are read with Tesseract OCR at upload, so a phrase from inside a scanned letter is searchable straight away."],
  ["Where is our data stored?", "Each company gets its own server with its own master key and backups. Nothing is shared between companies."],
];
