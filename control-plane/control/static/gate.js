// Wake gate: in office hours, start the server and poll until it answers, then go to it.
// After hours, the same happens only after the person presses "Open now" (credits).
(function () {
  var el = document.getElementById("gate");
  if (!el) return;
  var slug = el.dataset.slug, state = el.dataset.state, msg = document.getElementById("msg");
  function say(t) { if (msg) msg.textContent = t; }
  function poll() {
    fetch("/api/gate/" + slug + "/status", { credentials: "same-origin" }).then(function (r) { return r.json(); })
      .then(function (st) {
        if (st.state === "awake") { say("Ready. Opening your vault…"); location.href = st.url; return; }
        setTimeout(poll, 3000);
      }).catch(function () { setTimeout(poll, 5000); });
  }
  function wake(afterHours) {
    var body = new URLSearchParams();
    if (afterHours) body.set("after_hours", "true");
    return fetch("/api/gate/" + slug + "/wake", { method: "POST", body: body, credentials: "same-origin" })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) {
        if (!res.ok) { say(res.j.detail || "Could not start the vault. Try again in a minute."); return; }
        say("Unlocking your vault…"); poll();
      });
  }
  var open = document.getElementById("open");
  if (open) { open.addEventListener("click", function () { open.disabled = true; wake(true); }); return; }
  if (state === "asleep" && msg) wake(false);
  else if ((state === "starting" || state === "stopping") && msg) poll();
})();
