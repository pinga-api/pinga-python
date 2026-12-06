from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, Union

import httpx
import pytest

from pinga import AsyncPinga, Pinga, _core

API_KEY = "pg_test_abcdefghijklmnopqrstuvwxyz012345"
BASE_URL = "https://api.test"

Reply = Union[httpx.Response, Exception, Callable[[httpx.Request], httpx.Response]]


def json_response(status: int, body: Any, headers: dict[str, str] | None = None) -> httpx.Response:
    return httpx.Response(status, json=body, headers=headers)


def problem(status: int, type_: str, **extra: Any) -> httpx.Response:
    body = {"type": type_, "title": "Erro", "status": status, "trace_id": "00-trace-01", **extra}
    return httpx.Response(status, json=body, headers={"Content-Type": "application/problem+json"})


@dataclass
class Mock:
    replies: list[Reply]
    requests: list[httpx.Request] = field(default_factory=list)

    def handle(self, request: httpx.Request) -> httpx.Response:
        request.read()
        self.requests.append(request)
        if not self.replies:
            raise AssertionError(f"requisição inesperada: {request.method} {request.url}")
        reply = self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]
        if isinstance(reply, Exception):
            raise reply
        if callable(reply) and not isinstance(reply, httpx.Response):
            return reply(request)
        return reply

    def body(self, index: int = 0) -> Any:
        return json.loads(self.requests[index].content)

    def sync_client(self, **options: Any) -> Pinga:
        return Pinga(
            api_key=API_KEY, base_url=BASE_URL, http_client=httpx.Client(transport=httpx.MockTransport(self.handle)), **options
        )

    def async_client(self, **options: Any) -> AsyncPinga:
        return AsyncPinga(
            api_key=API_KEY,
            base_url=BASE_URL,
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(self.handle)),
            **options,
        )


@pytest.fixture
def sleeps(monkeypatch: pytest.MonkeyPatch) -> list[float]:
    """Substitui as esperas do SDK: os testes não dormem e registram cada espera pedida."""
    recorded: list[float] = []

    async def fake_async_sleep(seconds: float) -> None:
        recorded.append(seconds)

    monkeypatch.setattr(_core, "_sleep", recorded.append)
    monkeypatch.setattr(_core, "_async_sleep", fake_async_sleep)
    return recorded


@pytest.fixture(autouse=True)
def clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PINGA_API_KEY", raising=False)
    monkeypatch.delenv("PINGA_BASE_URL", raising=False)


def mock(*replies: Reply) -> Mock:
    return Mock(list(replies))
