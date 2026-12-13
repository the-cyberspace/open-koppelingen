"""Gedeelde fixtures: start de mock-server en de webhook-ontvanger op een vrije poort."""

from __future__ import annotations

import sys
import threading
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "examples" / "mock-server"))
sys.path.insert(0, str(ROOT / "examples" / "webhook"))

import mock_server  # noqa: E402
import ontvanger  # noqa: E402

SPECS = {
    "energy": ROOT / "examples" / "openapi" / "energie-verbruik-tarieven.openapi.yaml",
    "waste": ROOT / "examples" / "openapi" / "afvalkalender.openapi.yaml",
}


def _serve(server):
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return thread


@pytest.fixture(scope="session")
def specs() -> dict[str, dict]:
    return {name: yaml.safe_load(path.read_text(encoding="utf-8")) for name, path in SPECS.items()}


@pytest.fixture()
def mock(monkeypatch):
    """Verse mock-server per test (schone webhook- en rate-limit-status)."""
    monkeypatch.setenv("MOCK_QUIET", "1")
    server = mock_server.make_server("127.0.0.1", 0, token="demo-token", rate_limit=1000)
    _serve(server)
    host, port = server.server_address
    yield f"http://{host}:{port}"
    server.shutdown()
    server.server_close()


@pytest.fixture()
def receiver_factory(monkeypatch):
    monkeypatch.setenv("MOCK_QUIET", "1")
    servers = []

    def factory(secret: str):
        server = ontvanger.make_receiver(secret, "127.0.0.1", 0)
        _serve(server)
        servers.append(server)
        return server

    yield factory
    for server in servers:
        server.shutdown()
        server.server_close()
