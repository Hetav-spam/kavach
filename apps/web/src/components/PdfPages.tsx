import { useEffect, useRef, useState } from "react";

/**
 * Renders a PDF onto canvases with pdf.js, inside our own page. Used where the screen is guarded: the browser's own PDF
 * viewer has save and print buttons that bypass the guard, and Android's and Linux's web views have no PDF viewer.
 * Loaded on demand, so the rest of the app doesn't carry it. The legacy build also runs on older iPhone web views.
 */
export function PdfPages({ blob, title }: { blob: Blob; title: string }) {
  const host = useRef<HTMLDivElement>(null);
  const [state, setState] = useState<"loading" | "ready" | "error">("loading");

  useEffect(() => {
    let cancelled = false;
    let destroy: (() => void) | undefined;
    (async () => {
      try {
        const pdfjs = await import("pdfjs-dist/legacy/build/pdf.mjs");
        pdfjs.GlobalWorkerOptions.workerSrc = (await import("pdfjs-dist/legacy/build/pdf.worker.min.mjs?url")).default;
        const task = pdfjs.getDocument({ data: new Uint8Array(await blob.arrayBuffer()) });
        destroy = () => void task.destroy();
        const pdf = await task.promise;
        const el = host.current;
        if (!el || cancelled) return;
        const width = Math.max(el.clientWidth - 16, 280);
        const ratio = Math.min(window.devicePixelRatio || 1, 2);
        for (let n = 1; n <= pdf.numPages && !cancelled; n++) {
          const page = await pdf.getPage(n);
          const viewport = page.getViewport({ scale: (width / page.getViewport({ scale: 1 }).width) * ratio });
          const canvas = document.createElement("canvas");
          canvas.width = viewport.width;
          canvas.height = viewport.height;
          canvas.style.width = `${viewport.width / ratio}px`;
          canvas.setAttribute("aria-label", `${title}, page ${n} of ${pdf.numPages}`);
          el.appendChild(canvas);
          await page.render({ canvas, viewport }).promise;
          if (n === 1 && !cancelled) setState("ready");
        }
      } catch {
        if (!cancelled) setState("error");
      }
    })();
    return () => {
      cancelled = true;
      destroy?.();
      host.current?.replaceChildren();
    };
  }, [blob, title]);

  return (
    <>
      {state === "loading" && <div className="viewer-msg"><span className="spinner" /> Rendering…</div>}
      {state === "error" && <div className="viewer-msg">Could not display this PDF.</div>}
      <div ref={host} className="viewer-pages" />
    </>
  );
}
