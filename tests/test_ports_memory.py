import httpx
import pytest

from app.ports.memory import MemoryPort
from app.settings import Settings


class _Resp:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


def test_memory_search_parses_results(monkeypatch):
    settings = Settings(mem0_url="http://mem0.test", mem0_api_key="k", mem0_user_id="u1")

    def fake_post(url, json=None, headers=None, timeout=None):
        assert url.endswith("/search")
        assert headers["X-API-Key"] == "k"
        assert json["query"] == "preferência"
        return _Resp({"results": [{"id": "1", "memory": "gosta de café", "score": 0.9}]})

    class FakeClient:
        def __init__(self, *a, **k):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def post(self, *a, **k):
            return fake_post(*a, **k)

    monkeypatch.setattr(httpx, "Client", FakeClient)
    hits = MemoryPort(settings).search("preferência", limit=3)
    assert len(hits) == 1
    assert hits[0].memory == "gosta de café"
