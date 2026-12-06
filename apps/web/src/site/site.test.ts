import { describe, expect, it } from "vitest";
import { PRICING, rupees } from "./content";
import { renderPage } from "./layout";
import { checkPage } from "./plugin";
import { fileFor, notFoundPage, sitePages, sitemapXml } from "./pages";

const pages = sitePages();
const paths = new Set(pages.map((p) => p.path));

describe("website", () => {
  it("renders every page with one h1, the frame and no inline script or style", () => {
    for (const p of [...pages, notFoundPage()]) expect(() => checkPage(p, renderPage(p))).not.toThrow();
  });
  it("has the pages the design lists", () => {
    for (const p of ["/", "/security", "/features", "/features/roles", "/pricing", "/download", "/help", "/privacy", "/terms", "/security-disclosure"])
      expect(paths.has(p)).toBe(true);
  });
  it("only links to pages that exist, the dashboard or the API", () => {
    for (const p of pages) {
      for (const [, href] of renderPage(p).matchAll(/href="(\/[^"#]*)/g)) {
        const ok = paths.has(href) || href.startsWith("/app") || href.startsWith("/site/") || /^\/(favicon|apple-touch|site\.webmanifest)/.test(href);
        expect(ok, `${p.path} links to ${href}`).toBe(true);
      }
    }
  });
  it("shows prices from the one data file only once they are published", () => {
    const html = pages.map(renderPage).join("");
    for (const plan of PRICING.plans) {
      expect(html.includes(`data-yearly="${rupees(plan.yearly)}"`)).toBe(PRICING.published);
    }
    for (const plan of PRICING.plans.filter((p) => p.fee)) expect(html.includes(`${rupees(plan.fee)}/month`)).toBe(PRICING.published);
  });
  it("keeps the 404 page out of the sitemap and maps paths to files", () => {
    expect(sitemapXml(pages)).not.toContain("/404");
    expect(fileFor("/")).toBe("index.html");
    expect(fileFor("/features/roles")).toBe("features/roles.html");
  });
});
