// Opens Razorpay Checkout; on success posts the three ids to /checkout/return, where the server verifies the
// signature and re-fetches the payment before anything counts as paid.
(function () {
  var b = document.getElementById("pay");
  if (!b) return;
  b.addEventListener("click", function () {
    var d = b.dataset;
    var rzp = new Razorpay({
      key: d.key, order_id: d.order, amount: d.amount, currency: "INR", name: d.name, description: d.description,
      prefill: { email: d.email }, notes: { company: d.company }, theme: { color: "#203864" },
      handler: function (r) {
        var f = document.getElementById("done");
        f.razorpay_order_id.value = r.razorpay_order_id;
        f.razorpay_payment_id.value = r.razorpay_payment_id;
        f.razorpay_signature.value = r.razorpay_signature;
        f.submit();
      }
    });
    rzp.open();
  });
})();
