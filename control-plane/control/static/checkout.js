// Opens Razorpay Checkout for a one-time order (data-order) or an AutoPay mandate (data-subscription); on success
// posts the ids and signature back, where the server verifies them before anything counts.
(function () {
  var b = document.getElementById("pay");
  if (!b) return;
  b.addEventListener("click", function () {
    var d = b.dataset;
    var opts = {
      key: d.key, currency: d.currency || "INR", name: d.name, description: d.description,
      prefill: { email: d.email }, notes: { company: d.company }, theme: { color: "#203864" },
      handler: function (r) {
        var f = document.getElementById("done");
        Object.keys(r).forEach(function (k) { if (f[k]) f[k].value = r[k]; });
        f.submit();
      }
    };
    if (d.subscription) { opts.subscription_id = d.subscription; }
    else { opts.order_id = d.order; opts.amount = d.amount; }
    new Razorpay(opts).open();
  });
})();
