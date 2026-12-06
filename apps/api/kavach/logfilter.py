"""Logging filters that keep personal data out of server logs."""
import logging


class NoQueryStrings(logging.Filter):
    """Access log lines keep the path but never the query string: search terms and IDs stay out of server logs."""

    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.args, tuple) and len(record.args) >= 3 and isinstance(record.args[2], str):
            record.args = (*record.args[:2], record.args[2].split("?", 1)[0], *record.args[3:])
        return True
