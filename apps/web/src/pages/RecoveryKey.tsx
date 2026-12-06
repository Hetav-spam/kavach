import { useState, type FormEvent } from "react";
import { Download, KeyRound, LogOut, ShieldAlert } from "lucide-react";
import { api, ApiError } from "../api";
import { useAuth } from "../auth";
import { StackedLogo } from "../components/Logo";
import { saveBlob } from "../components/download";

/** One-time step after setup: the first admin saves the company's recovery key (the master key) and proves it. */
export function RecoveryKey() {
  const { logout, refreshConfig } = useAuth();
  const [downloaded, setDownloaded] = useState(false);
  const [stored, setStored] = useState(false);
  const [chars, setChars] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const download = async () => {
    setError(null);
    try {
      saveBlob(await api.recoveryKey(), "kavach-recovery-key.txt");
      setDownloaded(true);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not download the recovery key.");
    }
  };

  const confirm = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await api.confirmRecoveryKey(chars);
      await refreshConfig();
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not confirm the recovery key.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="login-page">
      <div className="login-brand"><StackedLogo height={72} /></div>
      <form className="card stack" style={{ width: "min(520px, 100%)" }} onSubmit={confirm}>
        <div>
          <h2><KeyRound size={20} /> Save your recovery key</h2>
          <p className="muted">
            Your documents are encrypted with a key that belongs only to your company. This recovery key is the only
            way to restore them on a new server.
          </p>
        </div>
        <div className="callout callout-bad" role="note">
          <ShieldAlert size={16} />
          <span><b>Kavach cannot recover this key.</b> We don't keep a copy, and after you confirm, it can never be
          downloaded or shown again. If it is lost, encrypted documents cannot be restored.</span>
        </div>
        <ol className="stack" style={{ paddingLeft: "1.2rem", margin: 0 }}>
          <li>Download the recovery key file.</li>
          <li>Store it offline in two safe places, such as a password manager and a sealed printout. Don't email it.</li>
          <li>Type the last 8 characters of the key to confirm you have it.</li>
        </ol>
        <button type="button" className="btn btn-primary btn-block" onClick={() => void download()}>
          <Download size={16} /> {downloaded ? "Download again" : "Download recovery key"}
        </button>
        <label className="field"><span>Last 8 characters of the key</span>
          <input className="input mono" value={chars} onChange={(e) => setChars(e.target.value)} required
                 pattern="\s*[0-9a-fA-F]{8}\s*" maxLength={10} autoComplete="off" disabled={!downloaded} />
        </label>
        <label className="check">
          <input type="checkbox" checked={stored} onChange={(e) => setStored(e.target.checked)} disabled={!downloaded} />
          <span>I have stored the recovery key safely and understand it cannot be shown again.</span>
        </label>
        {error && <div className="callout callout-bad" role="alert">{error}</div>}
        <button className="btn btn-primary btn-block" disabled={!downloaded || !stored || busy}>
          {busy ? "Confirming…" : "Confirm and continue"}
        </button>
        <button type="button" className="btn btn-ghost btn-block" onClick={logout}><LogOut size={16} /> Sign out</button>
      </form>
    </div>
  );
}
