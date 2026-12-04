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
- [ ] `docker compose up --build` verified on the team laptop (CI already builds and boots it on Linux)

## Owner (manual)
- [ ] Ollama Cloud API key → `.env` (`OLLAMA_API_KEY=`)
- [ ] Docker Desktop installed + image built once at home (Wi-Fi at venue may be slow)
- [ ] Back up `secrets/master_key` to the pen drive
- [ ] Record backup demo video; copy repo zip + video to Drive and pen drive
- [ ] Fill deck slide 5 ticks from the test run; slide 4 "git clone <repo>" → repo is private: show it from the laptop
- [ ] Decide whether to mention post-quantum crypto (not in the submitted deck)
