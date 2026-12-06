from __future__ import annotations

import pytest

from .conftest import json_response, mock


def test_iteracao_percorre_todas_as_paginas() -> None:
    m = mock(
        json_response(200, {"data": [{"id": 1}], "has_more": True, "next_cursor": "opaco=="}),
        json_response(200, {"data": [{"id": 2}], "has_more": True, "next_cursor": "opaco2"}),
        json_response(200, {"data": [{"id": 3}], "has_more": False}),
    )
    page = m.sync_client().suppressions.list({"search": "a", "limit": 1})
    assert [s["id"] for s in page] == [1, 2, 3]  # type: ignore[comparison-overlap]
    # O cursor é opaco: vai como veio, e os filtros se repetem em toda página.
    assert m.requests[1].url.params["cursor"] == "opaco=="
    assert m.requests[2].url.params["search"] == "a"
    assert "cursor" not in m.requests[0].url.params


def test_cursor_inicial_do_chamador() -> None:
    m = mock(json_response(200, {"data": [], "has_more": False}))
    m.sync_client().webhooks.list({"cursor": "c9"})
    assert m.requests[0].url.params["cursor"] == "c9"


def test_has_more_sem_cursor_para() -> None:
    m = mock(json_response(200, {"data": [{"id": 1}], "has_more": True, "next_cursor": None}))
    page = m.sync_client().templates.list()
    assert not page.has_next_page()
    assert len(list(page)) == 1
    assert len(m.requests) == 1
    with pytest.raises(RuntimeError):
        page.next_page()


def test_iter_pages() -> None:
    m = mock(
        json_response(200, {"data": [1, 2], "has_more": True, "next_cursor": "x"}),
        json_response(200, {"data": [3], "has_more": False}),
    )
    pages = list(m.sync_client().deliveries.list().iter_pages())
    assert [p.data for p in pages] == [[1, 2], [3]]
