import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { api, onApiError, tokenStore, type AppConfig, type User } from "./api";
import { useToast } from "./components/Toast";

interface AuthState {
  user: User | null;
  config: AppConfig | null;
  ready: boolean;
  login: (username: string, password: string) => Promise<void>;
  /** Store a token + user returned by setup or a password change. */
  setSession: (token: string, user: User) => void;
  logout: () => void;
  can: (permission: string) => boolean;
  refreshConfig: () => Promise<void>;
}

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
          toast.error("Not allowed for your role (403)");
        } else {
          toast.error(err.message);
        }
      }),
    [toast, logout],
  );

  const login = useCallback(
    async (username: string, password: string) => {
      const res = await api.login(username, password);
      tokenStore.set(res.token);
      setUser(res.user);
      if (!config) void refreshConfig();
    },
    [config, refreshConfig],
  );

  const setSession = useCallback((token: string, u: User) => {
    tokenStore.set(token);
    setUser(u);
  }, []);

  const value = useMemo<AuthState>(
    () => ({
      user,
      config,
      ready,
      login,
      setSession,
      logout,
      refreshConfig,
      can: (p) => !!user?.permissions.includes(p),
    }),
    [user, config, ready, login, setSession, logout, refreshConfig],
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function useAuth(): AuthState {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("useAuth outside AuthProvider");
  return ctx;
}
