import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { api, onApiError, tokenStore, type AppConfig, type SignIn, type User } from "./api";
import { useToast } from "./components/Toast";

interface AuthState {
  user: User | null;
  config: AppConfig | null;
  ready: boolean;
  /** Password sign-in (null = one-click demo account). Returns the pending code challenge when one was sent, else null. */
  login: (username: string, password: string | null) => Promise<OtpPending | null>;
  /** Finish a sign-in or setup answer: store the session, or return the emailed-code challenge. */
  finish: (res: SignIn) => OtpPending | null;
  /** Store a token + user returned by setup or a password change. */
  setSession: (token: string, user: User) => void;
  logout: () => void;
  can: (permission: string) => boolean;
  refreshConfig: () => Promise<void>;
}

/** A second sign-in step: an emailed code (email) or an authenticator app code (totp: true). */
export type OtpPending = { challenge: string; email: string; totp?: boolean };

const Ctx = createContext<AuthState | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const toast = useToast();
  const [user, setUser] = useState<User | null>(null);
  const [config, setConfig] = useState<AppConfig | null>(null);
  const [ready, setReady] = useState(false);

  const logout = useCallback(() => {
    tokenStore.clear();
    setUser(null);
    if (location.hash && location.hash !== "#/") location.hash = "#/";
  }, []);

  const refreshConfig = useCallback(async () => {
    try {
      setConfig(await api.config());
    } catch {
      /* toast already shown */
    }
  }, []);

  // Restore session from sessionStorage + load config.
  useEffect(() => {
    let cancelled = false;
    (async () => {
      await refreshConfig();
      if (tokenStore.get()) {
        try {
          const me = await api.me();
          if (!cancelled) setUser(me);
        } catch {
          tokenStore.clear();
        }
      }
      if (!cancelled) setReady(true);
    })();
    return () => {
      cancelled = true;
    };
  }, [refreshConfig]);

  // Global error policy: 401 → back to login, 403 → role toast, others → message toast.
  useEffect(
    () =>
      onApiError((err) => {
        if (err.status === 401) {
          if (tokenStore.get()) toast.error("Session expired. Please sign in again.");
          logout();
        } else if (err.status === 403) {
          // Approval rules explain themselves ("…needs approval… Ask on the Approvals page"); keep those messages.
          toast.error(/approval/i.test(err.message) ? err.message : "Not allowed for your role (403)");
        } else {
          toast.error(err.message);
        }
      }),
    [toast, logout],
  );

  const setSession = useCallback((token: string, u: User) => {
    tokenStore.set(token);
    setUser(u);
    api.me().then(setUser, () => {}); // adds what only /me carries (open upload requests)
  }, []);

  const finish = useCallback(
    (res: SignIn): OtpPending | null => {
      if ("otp_required" in res) return { challenge: res.challenge, email: res.email };
      if ("totp_required" in res) return { challenge: res.challenge, email: "", totp: true };
      setSession(res.token, res.user);
      return null;
    },
    [setSession],
  );

  const login = useCallback(
    async (username: string, password: string | null) => {
      const pending = finish(await (password === null ? api.demoLogin(username) : api.login(username, password)));
      if (!pending && !config) void refreshConfig();
      return pending;
    },
    [config, refreshConfig, finish],
  );

  const value = useMemo<AuthState>(
    () => ({
      user,
      config,
      ready,
      login,
      finish,
      setSession,
      logout,
      refreshConfig,
      can: (p) => !!user?.permissions.includes(p),
    }),
    [user, config, ready, login, finish, setSession, logout, refreshConfig],
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function useAuth(): AuthState {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("useAuth outside AuthProvider");
  return ctx;
}
