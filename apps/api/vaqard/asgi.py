"""ASGI entry point: `uvicorn vaqard.asgi:app`."""
import logging

from .logfilter import NoQueryStrings
from .main import create_app

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logging.getLogger("uvicorn.access").addFilter(NoQueryStrings())
app = create_app()
