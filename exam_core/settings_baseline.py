"""Isolated settings for the Phase 1B legacy-runtime baseline.

The application settings remain unchanged.  PostgreSQL connection values come
from the environment, and every connection is forced into transaction-level
read-only mode so validation commands cannot modify the operational database.
"""

from .settings import *  # noqa: F403


DATABASES = {
    "default": {
        **DATABASES["default"],  # noqa: F405
        "CONN_MAX_AGE": 0,
        "OPTIONS": {"options": "-c default_transaction_read_only=on"},
    }
}
