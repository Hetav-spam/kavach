import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { App } from "./App";
import { AuthProvider } from "./auth";
import { ToastProvider } from "./components/Toast";
import { startNativeCaptureAudit } from "./components/ScreenGuard";
import { initNative, needsServer } from "./native";
import { ConnectServer } from "./pages/ConnectServer";
// Self-hosted fonts (offline demo, desktop and mobile builds). Each file is split by unicode-range,
// so browsers only fetch the subsets a page uses.
import "@fontsource/public-sans/400.css";
import "@fontsource/public-sans/500.css";
import "@fontsource/public-sans/600.css";
import "@fontsource/public-sans/700.css";
import "@fontsource/ibm-plex-mono/400.css";
import "@fontsource/ibm-plex-mono/500.css";
import "./styles.css";
import "./kv.css";

// Inside the native apps the platform is resolved first, and the company server is asked for once.
void initNative().then(() => {
  startNativeCaptureAudit();
  createRoot(document.getElementById("root")!).render(
    <StrictMode>
      {needsServer() ? (
        <ConnectServer />
      ) : (
        <ToastProvider>
          <AuthProvider>
            <App />
          </AuthProvider>
        </ToastProvider>
      )}
    </StrictMode>,
  );
});
