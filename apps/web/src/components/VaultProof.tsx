import { useEffect, useState } from "react";
import { HardDrive } from "lucide-react";
import { api, type KDocument, type VaultProof } from "../api";
import { Modal } from "./Modal";
import { formatBytes, hexDump } from "../format";

export function VaultProofModal({ doc, onClose }: { doc: KDocument; onClose: () => void }) {
  const [proof, setProof] = useState<VaultProof | null>(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    api.vaultProof(doc.id).then(setProof, () => setFailed(true));
  }, [doc.id]);

  return (
    <Modal wide onClose={onClose} title={<span><HardDrive size={18} /> Vault bytes · {doc.filename}</span>}>
      {!proof && !failed && <div className="viewer-msg"><span className="spinner" /> Reading raw file from disk…</div>}
      {failed && <div className="viewer-msg">Could not read vault proof.</div>}
      {proof && (
        <div className="stack">
          <div className="proof-stats">
            <div>
              <span className="label">Entropy</span>
              <strong className="mono">{proof.entropy_bits_per_byte.toFixed(3)}</strong>
              <span className="muted small"> bits/byte (max 8.000)</span>
            </div>
            <div>
              <span className="label">Size on disk</span>
              <strong>{formatBytes(proof.size)}</strong>
            </div>
            <div>
              <span className="label">Key wrap</span>
              <strong>{proof.key_wrap}</strong>
            </div>
          </div>
          <div className="path-line">
            Path on disk: <span className="mono">{proof.path}</span>
          </div>
          <pre className="hexdump">{hexDump(proof.head_hex)}</pre>
          <p className="callout callout-ok">
            Ciphertext only — not readable on disk. Near-8.0 entropy means the bytes are indistinguishable from random;
            no filename, text or file header leaks.
          </p>
        </div>
      )}
    </Modal>
  );
}
