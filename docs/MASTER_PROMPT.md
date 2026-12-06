# Master prompt (owner's brief)

**Update 6 Dec 2026 (owner):** Kavach is now a commercial product of **Harkeswanen**, no longer the 2AM Coders hackathon entry.

Source: team dashboard + submitted deck (`Kavach_NUC-09_2AM_Coders.pdf`) + IMS finale playbook, 4 Dec 2026.

- Problem **NUC-09 · Encrypted document vault with OCR search**, Nucleii & PMO track, IMS Hackathon 2026. Finale on
  **5 Dec 2026** at IMS, Ahmedabad: present, receive a change request, build it in 3 hours, present again.
- Playbook build list: pages Login, Upload, Search, Audit log; 3 roles (employee own / HR department / admin all);
  encrypt before saving with keys outside the code and prove the stored file is unreadable; type detected and editable;
  OCR + full-text search with highlights limited to allowed files; audit of every upload, view, download, search,
  read-only for users; 10 sample documents, 4 scanned; open source only, AI via Ollama, fictional data, README with
  Docker or one command; PPT security note, role matrix, search demo.
- Build a proper production-style project, **same monorepo approach and system design as Invaq**
  (pnpm + Turborepo, apps/ + packages/, MASTER_PLAN/chat-log/checklist docs, CLAUDE.md, graphify, CI, PR per change).
- New repo on the **second GitHub account (Hetav-spam), private**, created via Composio (main account's Actions minutes are used up).
- No Cloudflare-style services that could turn paid or interfere with Invaq. GitHub Actions is fine on the new account.
- Pre-build the deck's likely final-round changes (watermark, retention, two-person delete, new role, new type) but do
  **not** claim them in the deck.
- Owner wants "quantum" security → done honestly as post-quantum cryptography (ML-KEM-768 + X25519 key wrap,
  SHA3-256 chain, ML-DSA-65 signed checkpoints).
- Hosting: only Hostinger shared hosting → no server deploy; demo runs on a laptop with Docker.
- AI: owner's Mac can't run local models → **Ollama Cloud** via API key; rules-only fallback.
- Ask questions up front; keep docs updated; collect owner's manual steps for the end.
