from datetime import UTC, datetime
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from security_audit import rate_limits


@pytest.fixture
def rate_limit_clock(monkeypatch):
    """Control only the limiter's clock; leave Django's shared clock alone."""
    clock = Mock(return_value=datetime(2026, 8, 30, 12, 0, 10, tzinfo=UTC))
    monkeypatch.setattr(rate_limits, "timezone", SimpleNamespace(now=clock))
    return clock
