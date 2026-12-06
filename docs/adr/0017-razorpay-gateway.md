# 0017. Razorpay as the payment gateway

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

**Status:** proposed, 6 Dec 2026 (owner's choice pending; BillDesk and Cashfree were the alternatives)

## Context
Harkeswanen sells to Indian companies, who pay by UPI, cards and net banking and expect GST invoices. The plan asks
for pay-first provisioning, renewals and prepaid credit packs. Invaq's pricing docs assumed BillDesk.

## Decision
Razorpay: self-serve onboarding, a public Orders API, Checkout with UPI, HMAC-signed webhooks, and UPI AutoPay
(Subscriptions) for later. All gateway calls are in `control/gateway.py`, so switching means replacing one module.

Trust rule: an order is paid only when the checkout signature (`order_id|payment_id`, HMAC-SHA256 with the key secret)
or the webhook signature (raw body, HMAC-SHA256 with the webhook secret) checks out **and** the payment fetched back
from Razorpay is `captured`, for that order, for the exact amount. Webhook event ids are stored so replays are ignored.

## Consequences
- About 2% per card/UPI payment (included in the costing's 4.18% worst case).
- Renewals are owner-initiated for now; AutoPay mandates need Razorpay Subscriptions and an RBI pre-debit notice.
- The webhook must be configured with events `payment.captured`, `order.paid`, `payment.failed`.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
<!-- /doc-log:end -->
