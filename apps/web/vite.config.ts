/// <reference types="vitest/config" />
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { vaqardSite } from "./src/site/plugin";

export default defineConfig({
  base: "./",
  plugins: [react(), vaqardSite(import.meta.dirname)],
  server: {
    port: 5173,
    proxy: {
      "/api": { target: "http://localhost:8000", changeOrigin: true },
    },
  },
  // The PDF renderer (pdf.js, ~500 kB) is its own chunk, loaded only when a guarded viewer opens a PDF.
  build: { outDir: "dist", emptyOutDir: true, chunkSizeWarningLimit: 600 },
  test: { environment: "node", include: ["src/**/*.test.ts"] },
});
