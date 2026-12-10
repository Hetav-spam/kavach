"""Payment gateway: Razorpay (UPI, cards, net banking). The only module that talks to the gateway, so swapping to
another Indian gateway means replacing this file.

Trust rules: a payment counts only when (1) the checkout signature or the webhook signature checks out with our
secret, and (2) we fetch the payment back from Razorpay's API and it says captured, for our order, for the exact
amount. The browser's word alone never marks anything paid.
"""
from __future__ import annotations

import hashlib
import hmac
import re
from dataclasses import dataclass

import httpx

API = "https://api.razorpay.com/v1"
SAFE_PATH = re.compile(r"/[a-z]+(/[A-Za-z0-9_]{1,64}(/[a-z_]+)?)?")


class GatewayError(RuntimeError):
    pass


@dataclass(frozen=True)
class Payment:
    id: str
    order_id: str
    amount: int
    status: str
    method: str


class Razorpay:
    name = "razorpay"

    def __init__(self, key_id: str, key_secret: str, webhook_secret: str, client: httpx.Client | None = None):
        self.key_id, self._secret, self._webhook_secret = key_id, key_secret, webhook_secret
        self._client = client or httpx.Client(timeout=20)

    @property
    def configured(self) -> bool:
        return bool(self.key_id and self._secret and self._webhook_secret)

    def _call(self, method: str, path: str, **kw) -> dict:
        if not self.configured:
            raise GatewayError("Payment gateway is not configured (CP_RAZORPAY_*)")
        if not SAFE_PATH.fullmatch(path):  # ids come from webhooks and checkout forms
            raise GatewayError("bad gateway id")
        try:
            r = self._client.request(method, API + path, auth=(self.key_id, self._secret), **kw)
        except httpx.HTTPError as exc:
            raise GatewayError(f"gateway unreachable: {exc}") from exc
        if r.status_code >= 400:
            raise GatewayError(f"gateway error {r.status_code}")
        return r.json()

    def create_order(self, amount: int, receipt: str, notes: dict[str, str], currency: str = "INR") -> str:
        data = self._call("POST", "/orders", json={"amount": amount, "currency": currency, "receipt": receipt[:40],
                                                   "notes": notes})
        return data["id"]

    def fetch_payment(self, payment_id: str) -> Payment:
        d = self._call("GET", f"/payments/{payment_id}")
        return Payment(d["id"], d.get("order_id") or "", int(d["amount"]), d["status"], d.get("method", ""))

    # -- AutoPay (Razorpay Subscriptions: UPI AutoPay, card and bank e-mandates) ----------------------------------
    def create_plan(self, period: str, amount: int, name: str, notes: dict[str, str]) -> str:
        data = self._call("POST", "/plans", json={"period": period, "interval": 1, "notes": notes,
                                                  "item": {"name": name[:80], "amount": amount, "currency": "INR"}})
        return data["id"]

    def create_subscription(self, plan_id: str, start_at: int, total_count: int, notes: dict[str, str]) -> dict:
        return self._call("POST", "/subscriptions", json={"plan_id": plan_id, "total_count": total_count,
                                                          "quantity": 1, "start_at": start_at, "customer_notify": 1,
                                                          "notes": notes})

    def cancel_subscription(self, subscription_id: str) -> None:
        self._call("POST", f"/subscriptions/{subscription_id}/cancel", json={"cancel_at_cycle_end": 0})

    def subscription_signature_ok(self, subscription_id: str, payment_id: str, signature: str) -> bool:
        mac = hmac.new(self._secret.encode(), f"{payment_id}|{subscription_id}".encode(), hashlib.sha256).hexdigest()
        return bool(self._secret) and hmac.compare_digest(mac, signature or "")

    def checkout_signature_ok(self, order_id: str, payment_id: str, signature: str) -> bool:
        mac = hmac.new(self._secret.encode(), f"{order_id}|{payment_id}".encode(), hashlib.sha256).hexdigest()
        return bool(self._secret) and hmac.compare_digest(mac, signature or "")

    def webhook_signature_ok(self, body: bytes, signature: str) -> bool:
        mac = hmac.new(self._webhook_secret.encode(), body, hashlib.sha256).hexdigest()
        return bool(self._webhook_secret) and hmac.compare_digest(mac, signature or "")
