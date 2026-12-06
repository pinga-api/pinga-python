from __future__ import annotations

import httpx
import pytest

from pinga import AsyncPinga, PingaError

from .conftest import json_response, mock, problem

SENT = {"delivery_id": "d1", "status": "queued"}
PARAMS = {"template": {"slug": "boas_vindas"}, "recipient": {"email": "ana@exemplo.com"}}


async def test_envio_assincrono_reusa_chave_nas_retentativas(sleeps: list[float]) -> None:
    m = mock(problem(503, "about:blank"), json_response(202, SENT))
    async with m.async_client() as client:
        assert await client.emails.send(PARAMS) == SENT  # type: ignore[arg-type]
    assert len(m.requests) == 2
    assert m.requests[0].headers["idempotency-key"] == m.requests[1].headers["idempotency-key"]
    assert len(sleeps) == 1


async def test_paginacao_assincrona() -> None:
    m = mock(
        json_response(200, {"data": [{"id": "a"}, {"id": "b"}], "has_more": True, "next_cursor": "c2"}),
        json_response(200, {"data": [{"id": "c"}], "has_more": False, "next_cursor": None}),
    )
    client = m.async_client()
    ids = [d["id"] async for d in client.deliveries.list({"status": "bounced"})]
    assert ids == ["a", "b", "c"]
    assert m.requests[1].url.params["cursor"] == "c2"
    assert m.requests[1].url.params["status"] == "bounced"


async def test_await_devolve_a_primeira_pagina() -> None:
    m = mock(
        json_response(200, {"data": [{"id": "a"}], "has_more": True, "next_cursor": "c2"}),
        json_response(200, {"data": [{"id": "b"}], "has_more": False}),
    )
    page = await m.async_client().templates.list({"limit": 1})
    assert [t["id"] for t in page.data] == ["a"]
    assert page.has_next_page()
    nxt = await page.next_page()
    assert [t["id"] for t in nxt.data] == ["b"]
    assert not nxt.has_next_page()


async def test_erro_assincrono() -> None:
    m = mock(problem(404, "https://pinga.api.br/errors/not-found"))
    with pytest.raises(PingaError) as info:
        await m.async_client().templates.get("x")
    assert info.value.status == 404
    assert info.value.trace_id == "00-trace-01"


async def test_sem_chave_recusa(monkeypatch: pytest.MonkeyPatch) -> None:
    with pytest.raises(ValueError):
        AsyncPinga(http_client=httpx.AsyncClient())
