import { useState, type FormEvent } from "react";
import { Server } from "lucide-react";
import { StackedLogo } from "../components/Logo";
import { setServer } from "../native";
import { normaliseServer } from "../protect";

/** First start of a native app: each company runs its own server, so the app asks for its address once. */
export function ConnectServer() {
  const [address, setAddress] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    const origin = normaliseServer(address);
    if (!origin) {
      setError("Enter your company's address, for example vaqard.vaquah.in. It must use https.");
      return;
    }
    setBusy(true);
    setError(null);
    try {
      const res = await fetch(`${origin}/api/health`);
      const body = (await res.json()) as { ok?: boolean };
      if (!res.ok || !body.ok) throw new Error("not a vault");
      setServer(origin);
      location.reload();
    } catch {
      setError("No vault answered at that address. Check it with your HR admin and try again.");
      setBusy(false);
    }
  };

  return (
    <div className="login-split">
      <main className="login-page">
        <div className="login-brand"><StackedLogo height={80} /></div>
        <div className="login-card card">
          <h2>Connect to your company</h2>
          <p className="muted" style={{ marginBottom: 20 }}>Your HR admin gives you your company's address. You only enter it once.</p>
          <form onSubmit={submit} className="stack">
            <label className="field">
              <span>Company address</span>
              <input value={address} onChange={(e) => setAddress(e.target.value)} placeholder="vaqard.vaquah.in"
                inputMode="url" autoCapitalize="none" autoCorrect="off" spellCheck={false} autoFocus required />
            </label>
            {error && <div className="callout callout-bad" role="alert">{error}</div>}
            <button className="btn btn-primary btn-lg btn-block" disabled={busy}>
              {busy ? <><span className="spinner" /> Checking…</> : <><Server size={16} /> Connect</>}
            </button>
          </form>
        </div>
      </main>
    </div>
  );
}
