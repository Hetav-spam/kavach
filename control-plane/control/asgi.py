"""Production entry point: uvicorn control.asgi:app (settings from CP_* environment variables)."""
from .bootstrap import build
from .main import create_app

app = create_app(build("web"))
