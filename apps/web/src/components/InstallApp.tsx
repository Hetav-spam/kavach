import { useEffect, useState } from "react";
import { Download } from "lucide-react";

type InstallPrompt = Event & { prompt: () => Promise<void>; userChoice: Promise<{ outcome: string }> };

const standalone = () => matchMedia("(display-mode: standalone)").matches || (navigator as { standalone?: boolean }).standalone === true;
const ios = () => /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);

/** "Install the app": Chrome/Edge (desktop, Android) offer a prompt; on iPhone and iPad we show the Safari steps. */
export function InstallApp() {
  const [prompt, setPrompt] = useState<InstallPrompt | null>(null);
  const [showIos, setShowIos] = useState(false);

  useEffect(() => {
    const onPrompt = (e: Event) => {
      e.preventDefault();
      setPrompt(e as InstallPrompt);
    };
    const onInstalled = () => setPrompt(null);
    addEventListener("beforeinstallprompt", onPrompt);
    addEventListener("appinstalled", onInstalled);
    return () => {
      removeEventListener("beforeinstallprompt", onPrompt);
      removeEventListener("appinstalled", onInstalled);
    };
  }, []);

  if (standalone()) return null;
  if (prompt) {
    return (
      <button type="button" className="btn btn-ghost btn-block install-app" onClick={async () => {
        await prompt.prompt();
        await prompt.userChoice;
        setPrompt(null);
      }}>
        <Download size={16} /> Install the Vaqard app
      </button>
    );
  }
  if (!ios()) return null;
  return showIos ? (
    <p className="muted small install-app">In Safari, tap Share, then <strong>Add to Home Screen</strong>.</p>
  ) : (
    <button type="button" className="btn btn-ghost btn-block install-app" onClick={() => setShowIos(true)}>
      <Download size={16} /> Add Vaqard to your Home Screen
    </button>
  );
}
