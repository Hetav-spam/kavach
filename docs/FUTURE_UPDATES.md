# Future updates

Things deliberately left for later, with why. Move an item to MASTER_PLAN when it is started.

## Control plane
- **UPI AutoPay / card mandates** for automatic renewals (Razorpay Subscriptions; RBI pre-debit notice 24 h before).
- **In-app banner and read-only messages** in the web app from the cell agent's `/_cell/status` (after the rename).
- **After-hours permission from the app's permission matrix** (PR 24) synced to the control plane, replacing the email
  list on the billing page.
- **Cloud AI switch in the app** (admin screen naming the provider) and an AI fallback chain in the app
  (Gemini 3.5 Flash-Lite → Ollama Cloud gemma4); the control plane already writes both settings.
- **Nightly encrypted backups** of each company server to Object Storage (Hyderabad) before every sleep, and their
  deletion on day 90.
- **Enterprise Plus warm standby** in Hyderabad.
- **Fleet updates**: staged rollout of new image tags to company servers with rollback.
- **Alembic migrations** for the records database before the first schema change after launch.
- **SMS/WhatsApp reminders** next to email.
- **Pilot sandbox**: a shared demo server with fictional data for the 14-day pilot.
