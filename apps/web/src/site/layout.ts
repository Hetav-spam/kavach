// The website's page frame (design: SiteNav, SiteSections footer): <head> with SEO and social tags, the sticky nav
// with Features mega menu and Sign in / Dashboard → (Dashboard only when signed in on this device), and the footer.
// Pure functions returning HTML strings; scripts and styles are files (no inline script or style attributes).
import { FEATURES, SITE } from "./content";
import { icon } from "./icons";

export const CSS_PATH = "/site/site.css";
export const JS_PATH = "/site/site.js";

export interface SitePage {
  /** URL path, e.g. "/pricing" or "/features/roles". */
  path: string;
  title: string;
  description: string;
  /** Content inside <main>. */
  body: string;
  /** Extra <head> content (structured data). */
  head?: string;
  noindex?: boolean;
}

const ESC: Record<string, string> = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
export const esc = (s: string) => s.replace(/[&<>"']/g, (c) => ESC[c]);

const NAV: [string, string][] = [
  ["/security", "Security"],
  ["/pricing", "Pricing"],
  ["/download", "Download"],
  ["/help", "Help"],
];

const current = (page: string, href: string) => (page === href || (href !== "/" && page.startsWith(`${href}/`)) ? ' aria-current="page"' : "");

function megaMenu(): string {
  const items = FEATURES.map(
    (f) => `<a href="/features/${f.slug}"><span class="kv-tile">${icon(f.icon)}</span><span><b>${esc(f.title)}</b><span>${esc(f.short)}</span></span></a>`,
  ).join("");
  return `<div class="kv-megamenu" id="features-menu" hidden>${items}<a href="/features" class="kv-megamenu-all"><span><b>All features</b><span>Everything in one place</span></span></a></div>`;
}

export function siteNav(path: string): string {
  const links = NAV.map(([href, label]) => `<a href="${href}"${current(path, href)}>${label}</a>`).join("");
  return `<div class="kv-stripe" aria-hidden="true"><i></i><i></i><i></i></div>
<header class="kv-sitenav">
  <div class="kv-wrap">
    <a href="/" class="kv-site-logo" aria-label="Vaqard home"><picture><source srcset="/site/brand/vaqard-horizontal-on-dark.svg" media="(prefers-color-scheme: dark)"><img src="/site/brand/vaqard-horizontal.svg" alt="Vaqard" width="116" height="33"></picture></a>
    <nav aria-label="Main">
      <div class="kv-navdrop"><button type="button" aria-expanded="false" aria-controls="features-menu"${current(path, "/features")}>Features ${icon("chevron")}</button>${megaMenu()}</div>
      ${links}
    </nav>
    <div class="kv-sitenav-end">
      <a href="${SITE.signIn}" data-signed-out>Sign in</a>
      <a class="kv-btn kv-btn--primary" href="${SITE.dashboard}">Dashboard ${icon("arrow")}</a>
      <button type="button" class="kv-navtoggle" aria-expanded="false" aria-controls="site-menu" aria-label="Menu">${icon("menu")}</button>
    </div>
  </div>
  <div class="kv-sitemenu" id="site-menu" hidden>
    <a href="/features">Features</a>${links}
    <div class="kv-sitemenu-cta"><a class="kv-btn kv-btn--secondary" href="${SITE.signIn}" data-signed-out>Sign in</a><a class="kv-btn kv-btn--primary" href="${SITE.dashboard}">Dashboard ${icon("arrow")}</a></div>
  </div>
</header>`;
}

export function siteFooter(): string {
  const col = (title: string, links: [string, string][]) =>
    `<div><h4>${title}</h4><ul>${links.map(([h, l]) => `<li><a href="${h}">${l}</a></li>`).join("")}</ul></div>`;
  return `<footer class="kv-sitefooter">
  <div class="kv-wrap">
    <div><img src="/site/brand/vaqard-horizontal-on-dark.svg" alt="Vaqard" width="116" height="33"><p>${esc(SITE.tagline)}</p></div>
    ${col("Product", [["/features", "Features"], ["/security", "Security"], ["/pricing", "Pricing"], ["/contact", "Contact sales"], ["/download", "Download"], [SITE.dashboard, "Dashboard"]])}
    ${col("Help", [["/help", "Guide"], ["/help#protected", "How files are protected"], ["/help#who", "Who can see what"], ["/#faq", "FAQ"]])}
    ${col("Legal", [["/privacy", "Privacy policy"], ["/terms", "Terms of service"], ["/refunds", "Refund and cancellation"], ["/about", "About"], ["/security-disclosure", "Security disclosure"]])}
    <div class="kv-sitefooter-base"><span>© 2026 ${esc(SITE.company)} · Vaqard</span><span>Sample data belongs to ${esc(SITE.sampleCompany)}.</span></div>
  </div>
</footer>`;
}

const JSON_LD = JSON.stringify({
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  name: SITE.name,
  applicationCategory: "BusinessApplication",
  operatingSystem: "Web",
  description: SITE.tagline,
  url: SITE.origin,
});

export function renderPage(p: SitePage): string {
  const url = `${SITE.origin}${p.path === "/" ? "/" : p.path}`;
  const title = p.path === "/" ? p.title : `${p.title} · Vaqard`;
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)}</title>
<meta name="description" content="${esc(p.description)}">
${p.noindex ? '<meta name="robots" content="noindex">' : `<link rel="canonical" href="${url}">`}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Vaqard">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(p.description)}">
<meta property="og:url" content="${url}">
<meta property="og:image" content="${SITE.origin}/site/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#132549">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/app/site.webmanifest">
<link rel="stylesheet" href="${CSS_PATH}">
<script type="application/ld+json">${JSON_LD}</script>
${p.head ?? ""}
<script src="${JS_PATH}" defer></script>
</head>
<body class="kv kv-site">
<a class="kv-skip" href="#main">Skip to content</a>
${siteNav(p.path)}
<main id="main">
${p.body}
</main>
${siteFooter()}
</body>
</html>
`;
}
