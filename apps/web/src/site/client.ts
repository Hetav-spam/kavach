// The website's only script (served as /site/site.js): menus, the signed-in swap and the pricing toggle.
// Kept as a string so the build writes it as a file; the pages carry no inline script.
export const SITE_JS = `(() => {
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  // Features mega menu and the phone menu: buttons with aria-controls toggle their panel.
  for (const b of $$("[aria-controls]")) {
    const panel = document.getElementById(b.getAttribute("aria-controls"));
    if (!panel) continue;
    b.addEventListener("click", (e) => {
      e.stopPropagation();
      const open = b.getAttribute("aria-expanded") !== "true";
      b.setAttribute("aria-expanded", String(open));
      panel.hidden = !open;
    });
  }
  const closeAll = () => {
    for (const b of $$("[aria-controls][aria-expanded=true]")) {
      b.setAttribute("aria-expanded", "false");
      const p = document.getElementById(b.getAttribute("aria-controls"));
      if (p) p.hidden = true;
    }
  };
  document.addEventListener("click", (e) => { if (!e.target.closest(".kv-megamenu, .kv-sitemenu")) closeAll(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeAll(); });
  // Signed in on this device: hide "Sign in", keep "Dashboard".
  let token = null;
  try { token = sessionStorage.getItem("kavach.token"); } catch (e) {}
  if (token) {
    fetch("/api/me", { headers: { Authorization: "Bearer " + token } }).then((r) => {
      if (r.ok) for (const el of $$("[data-signed-out]")) el.hidden = true;
    }).catch(() => {});
  }
  // Pricing: monthly / yearly.
  for (const b of $$("[data-billing]")) {
    b.addEventListener("click", () => {
      const period = b.dataset.billing;
      for (const o of $$("[data-billing]")) o.setAttribute("aria-pressed", String(o === b));
      for (const p of $$("[data-monthly]")) p.textContent = p.dataset[period];
    });
  }
})();
`;
