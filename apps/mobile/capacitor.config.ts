import type { CapacitorConfig } from "@capacitor/cli";
import identity from "./identity.json" with { type: "json" };

// One place for the app's ID and name (identity.json): the product is being renamed, see docs/runbooks/native-apps.md.
const config: CapacitorConfig = {
  appId: identity.appId,
  appName: identity.appName,
  webDir: "../web/dist",
  server: {
    // Gives the app its own origin (https://app.vaqard.invalid on Android, capacitor://app.vaqard.invalid on iOS).
    // ".invalid" can never be a real site, so no browser page can send this Origin: the server uses it to tell the
    // protected apps from a browser (vaqard/capture.py).
    hostname: "app.vaqard.invalid",
    androidScheme: "https",
  },
  android: { webContentsDebuggingEnabled: false, allowMixedContent: false },
  ios: { contentInset: "never", webContentsDebuggingEnabled: false },
};

export default config;
