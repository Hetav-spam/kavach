import { useState, type FormEvent } from "react";
import { Download, KeyRound, LogOut, ShieldAlert } from "lucide-react";
import { api, ApiError } from "../api";
import { useAuth } from "../auth";
import { StackedLogo } from "../components/Logo";
import { saveBlob } from "../components/download";

/** One-time step after setup: the first admin saves the company's recovery key (the master key) and proves it. */
export function RecoveryKey() {
  const { logout, refreshConfig, config } = useAuth();
  const canSplit = !!config?.features?.split_recovery;
  const [split, setSplit] = useState(canSplit);
  const [shares, setShares] = useState(5);
  const [threshold, setThreshold] = useState(3);
  const [downloaded, setDownloaded] = useState(false);
  const [stored, setStored] = useState(false);
  const [chars, setChars] = useState("");
  const [passphrase, setPassphrase] = useState("");
  const [again, setAgain] = useState("");
  const passOk = passphrase.length >= 12 && passphrase === again;
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const download = async () => {
    setError(null);
    try {
      if (split) saveBlob(await api.recoveryKey({ shares, threshold }), "vaqard-recovery-shares.zip");
      else saveBlob(await api.recoveryKey({ passphrase }), "vaqard-recovery-key.txt");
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
          <span><b>Vaqard cannot recover this key.</b> We don't keep a copy, and after you confirm, it can never be
          downloaded or shown again. If it is lost, encrypted documents cannot be restored.</span>
        </div>
        {canSplit && (
          <div className="stack">
            <label className="check">
              <input type="radio" name="mode" checked={split} disabled={downloaded} onChange={() => setSplit(true)} />
              <span><b>Split among people (recommended).</b> Each person gets one share; any {threshold} of {shares} rebuild the key, and no single person can lose or misuse it.</span>
            </label>
            {split && (
              <div className="grid-2">
                <label className="field"><span>Shares (people)</span>
                  <input className="input" type="number" min={2} max={10} value={shares} disabled={downloaded}
                         onChange={(e) => { const n = Number(e.target.value); setShares(n); if (threshold > n) setThreshold(n); }} />
                </label>
                <label className="field"><span>Needed to rebuild</span>
                  <input className="input" type="number" min={2} max={shares} value={threshold} disabled={downloaded}
                         onChange={(e) => setThreshold(Number(e.target.value))} />
                </label>
              </div>
            )}
            <label className="check">
              <input type="radio" name="mode" checked={!split} disabled={downloaded} onChange={() => setSplit(false)} />
              <span>One key file, kept by the company.</span>
            </label>
          </div>
        )}
        <ol className="stack" style={{ paddingLeft: "1.2rem", margin: 0 }}>
          {split ? (
            <>
              <li>Download the shares (a ZIP with one file per person).</li>
              <li>Give each file to a different person, for example each director, to keep offline. Then delete the ZIP.</li>
              <li>Type the last 8 characters of share 1's key line to confirm.</li>
            </>
          ) : (
            <>
              <li>Choose a passphrase (12+ characters). It locks the key file, so the file alone is useless to anyone who finds it. Vaqard can't recover the passphrase either.</li>
              <li>Download the key file and store it offline in two safe places. Keep the passphrase separately. Don't email either.</li>
              <li>Type the last 8 characters of the key line in the file to confirm you have it.</li>
            </>
          )}
        </ol>
        {!split && (
          <div className="grid-2">
            <label className="field"><span>Passphrase for the key file</span>
              <input className="input" type="password" value={passphrase} onChange={(e) => setPassphrase(e.target.value)}
                     minLength={12} maxLength={256} autoComplete="new-password" />
            </label>
            <label className="field"><span>Passphrase again</span>
              <input className="input" type="password" value={again} onChange={(e) => setAgain(e.target.value)}
                     autoComplete="new-password" />
            </label>
          </div>
        )}
        {!split && again && passphrase !== again && <p className="muted small">The passphrases don't match.</p>}
        <button type="button" className="btn btn-primary btn-block" disabled={!split && !passOk} onClick={() => void download()}>
          <Download size={16} /> {downloaded ? "Download again" : split ? `Download ${shares} shares` : "Download recovery key"}
        </button>
        {split && downloaded && <p className="muted small">Downloading again makes a new set of shares. Shares from different sets can't be mixed, so destroy the old set.</p>}
        <label className="field"><span>{split ? "Last 8 characters of share 1" : "Last 8 characters of the key line"}</span>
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
