# Finale checklist

Owner rule (from Invaq): every change that creates something to do before the event adds it here; tick only when done and verified.

## Build
- [x] Login + 3 roles, role gate on every request
- [x] Upload: encrypt before saving (AES-256-GCM, per-file key, ML-KEM-768 + X25519 wrap), key in Docker secret
- [x] Type detection (rules → Ollama Cloud → Other), editable by HR/Admin
- [x] OCR (Tesseract, in memory) + FTS5 search, highlighted, scope-filtered
- [x] Audit log: append-only triggers, SHA3-256 chain, ML-DSA-65 checkpoints
- [x] 10 fictional samples, 4 scans; 6 demo users
- [x] Deck test sheet automated (23 backend tests) + browser walk-through
- [x] Final-round changes behind flags (see FINAL_ROUND_CHANGES.md)
- [x] CI green on GitHub Actions (Hetav-spam/kavach, PR #1): API tests, web checks, Docker build + login smoke test
- [x] `docker compose up --build` verified on the team laptop (Docker 29.1.5, healthy)

## Owner (manual)
- [ ] Ollama Cloud API key → `.env` (`OLLAMA_API_KEY=`)
- [x] Docker Desktop installed + image built once at home: running at /Volumes/IMP-DATA/Desktop/kavach, 10 docs, search OK
- [x] Master key backed up to /Volumes/IMP-DATA/Kavach-backup/master_key (copy to pen drive too)
- [ ] Record backup demo video; copy repo zip + video to Drive and pen drive
- [x] Deck v2 (`Kavach_NUC-09_2AM_Coders_v2.pdf`): slide 5 results ticked from the test run, PQC on slides 2, 3, 5
- [ ] Slide 4 "git clone <repo>": repo is private, show it from the laptop
- [x] Post-quantum crypto: in deck v2 (owner asked, 5 Dec)
