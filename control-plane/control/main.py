"""Control-plane web app: sign-up and billing, wake gate, cell API, staff console."""
from __future__ import annotations

from fastapi import FastAPI, Request
from starlette.exceptions import HTTPException
from fastapi.responses import JSONResponse, Response
from fastapi.staticfiles import StaticFiles

from . import cells, console, gate, portal, verify
from .config import VERSION
from .web import HERE, Ctx, page

CSP = ("default-src 'self'; script-src 'self' https://checkout.razorpay.com; frame-src https://api.razorpay.com "
       "https://checkout.razorpay.com; connect-src 'self' https://lumberjack.razorpay.com; img-src 'self' data: "
       "https:; style-src 'self' 'unsafe-inline'; form-action 'self' https://*.razorpay.com; frame-ancestors 'none'; "
       "base-uri 'none'")


def create_app(c: Ctx) -> FastAPI:
    app = FastAPI(title="Harkeswanen control plane", version=VERSION, docs_url=None, redoc_url=None,
                  openapi_url=None)
    app.state.ctx = c
    app.mount("/static", StaticFiles(directory=str(HERE / "static")), name="static")
    for r in (portal.router, verify.router, gate.router, cells.router, console.router):
        app.include_router(r)

    @app.middleware("http")
    async def headers(request: Request, call_next) -> Response:  # noqa: ANN001
        resp = await call_next(request)
        resp.headers.setdefault("Content-Security-Policy", CSP)
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers.setdefault("Referrer-Policy", "same-origin")
        resp.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        if request.url.path.startswith(("/staff", "/billing", "/api", "/signup", "/auth")):
            resp.headers["Cache-Control"] = "no-store"
        return resp

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException) -> Response:
        if exc.status_code in (301, 302, 303) and exc.headers:
            return Response(status_code=303, headers=exc.headers)
        if request.url.path.startswith(("/api", "/webhooks")):
            return JSONResponse({"detail": exc.detail}, status_code=exc.status_code)
        return page(request, "message.html", exc.status_code, title="Something needs attention",
                    text=str(exc.detail))

    return app
