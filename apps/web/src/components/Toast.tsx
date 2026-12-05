import { createContext, useCallback, useContext, useMemo, useRef, useState, type ReactNode } from "react";
import { AlertTriangle, Award, CheckCircle2, Info, X } from "lucide-react";

type Kind = "error" | "success" | "info" | "milestone";
interface ToastItem {
  id: number;
  kind: Kind;
  text: string;
}

interface ToastApi {
  error: (text: string) => void;
  success: (text: string) => void;
  info: (text: string) => void;
  /** A guide milestone: the toast with the shield tile. */
  milestone: (text: string) => void;
}

const Ctx = createContext<ToastApi | null>(null);

export function ToastProvider({ children }: { children: ReactNode }) {
  const [items, setItems] = useState<ToastItem[]>([]);
  const nextId = useRef(1);

  const dismiss = useCallback((id: number) => setItems((xs) => xs.filter((t) => t.id !== id)), []);
  const push = useCallback(
    (kind: Kind, text: string) => {
      const id = nextId.current++;
      setItems((xs) => {
        // de-duplicate identical messages already on screen
        if (xs.some((t) => t.text === text && t.kind === kind)) return xs;
        return [...xs.slice(-3), { id, kind, text }];
      });
      window.setTimeout(() => dismiss(id), kind === "error" ? 6000 : 3500);
    },
    [dismiss],
  );

  const api = useMemo<ToastApi>(
    () => ({
      error: (t) => push("error", t),
      success: (t) => push("success", t),
      info: (t) => push("info", t),
      milestone: (t) => push("milestone", t),
    }),
    [push],
  );

  return (
    <Ctx.Provider value={api}>
      {children}
      <div className="toasts" role="status" aria-live="polite">
        {items.map((t) => (
          <div key={t.id} className={`toast toast-${t.kind}`}>
            {t.kind === "error" ? (
              <AlertTriangle size={18} />
            ) : t.kind === "milestone" ? (
              <span className="kv-milestone-icon" aria-hidden="true"><Award /></span>
            ) : t.kind === "success" ? (
              <CheckCircle2 size={18} />
            ) : (
              <Info size={18} />
            )}
            <span>{t.text}</span>
            <button className="icon-btn" onClick={() => dismiss(t.id)} aria-label="Dismiss">
              <X size={16} />
            </button>
          </div>
        ))}
      </div>
    </Ctx.Provider>
  );
}

export function useToast(): ToastApi {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("useToast outside ToastProvider");
  return ctx;
}
