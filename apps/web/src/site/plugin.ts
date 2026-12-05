// Vite plugin: after the dashboard build, writes the public website into dist/site/ (design: "Public website").
// The API serves it at / when KAVACH_FEATURES has `site`; the dashboard then lives at /app. Without the flag the
// files are simply unused. Every page is checked here, so a build never ships one without its heading or frame.
import { readFileSync } from "node:fs";
import { join } from "node:path";
import type { Plugin } from "vite";
import { SITE_JS } from "./client";
import { CSS_PATH, JS_PATH, renderPage, type SitePage } from "./layout";
import { fileFor, notFoundPage, robotsTxt, sitePages, sitemapXml } from "./pages";

const FONTS: [string, string, number][] = [
  ["Public Sans", "public-sans/files/public-sans-latin-400-normal.woff2", 400],
  ["Public Sans", "public-sans/files/public-sans-latin-500-normal.woff2", 500],
  ["Public Sans", "public-sans/files/public-sans-latin-600-normal.woff2", 600],
  ["Public Sans", "public-sans/files/public-sans-latin-700-normal.woff2", 700],
  ["IBM Plex Mono", "ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2", 400],
  ["IBM Plex Mono", "ibm-plex-mono/files/ibm-plex-mono-latin-500-normal.woff2", 500],
];

export function checkPage(p: SitePage, html: string): void {
  const fail = (why: string) => {
    throw new Error(`site ${p.path}: ${why}`);
  };
  if (html.split("<h1").length !== 2) fail("needs exactly one <h1>");
  if (!html.includes('<header class="kv-sitenav"') || !html.includes('<footer class="kv-sitefooter"')) fail("no header or footer");
  if (!html.includes('property="og:title"')) fail("no og:title");
  if (!p.noindex && !html.includes('rel="canonical"')) fail("no canonical link");
  if (/<script(?![^>]*\b(?:src=|type="application\/ld\+json"))/.test(html)) fail("inline script");
  if (/\sstyle="/.test(html)) fail("inline style attribute");
}

export function kavachSite(root: string): Plugin {
  return {
    name: "kavach-site",
    apply: "build",
    generateBundle() {
      const emit = (fileName: string, source: string | Uint8Array) => this.emitFile({ type: "asset", fileName, source });
      const modules = join(root, "node_modules", "@fontsource");
      const faces = FONTS.map(([family, file, weight]) => {
        const name = file.split("/").pop() as string;
        emit(`site/fonts/${name}`, readFileSync(join(modules, file)));
        return `@font-face{font-family:"${family}";font-style:normal;font-weight:${weight};font-display:swap;src:url(/site/fonts/${name}) format("woff2")}`;
      }).join("\n");
      const css = ["tokens.css", "site/bundle.css", "site/site.css"].map((f) => readFileSync(join(root, "src", f), "utf8"));
      emit(CSS_PATH.slice(1), `${faces}\n${css.join("\n")}`);
      emit(JS_PATH.slice(1), SITE_JS);
      const pages = sitePages();
      for (const p of [...pages, notFoundPage()]) {
        const html = renderPage(p);
        checkPage(p, html);
        emit(`site/${fileFor(p.path)}`, html);
      }
      emit("site/sitemap.xml", sitemapXml(pages));
      emit("site/robots.txt", robotsTxt());
    },
  };
}
