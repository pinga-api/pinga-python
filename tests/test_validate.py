"""``emails.validate``: validação de endereço no cadastro (``POST /v1/emails/validate``)."""

from __future__ import annotations

from typing import Any

import pytest

from pinga import PingaError

from .conftest import json_response, mock, problem

DELIVERABLE = {"email": "ana@exemplo.com.br", "result": "deliverable", "reason": None, "suggestion": None}
UNDELIVERABLE = {"email": "ana@exemplo", "result": "undeliverable", "reason": "invalid_syntax", "suggestion": None}
UNKNOWN = {"email": "ana@exemplo.com.br", "result": "unknown", "reason": None, "suggestion": None}
TYPO = {"email": "ana@gmial.com", "result": "undeliverable", "reason": "likely_typo", "suggestion": "ana@gmail.com"}


@pytest.mark.parametrize("body", [DELIVERABLE, UNDELIVERABLE, UNKNOWN], ids=lambda b: b["result"])
def test_devolve_o_resultado_como_retorno_normal(body: dict[str, Any]) -> None:
    m = mock(json_response(200, body))
    validation = m.sync_client().emails.validate(body["email"])

    assert validation == body
    request = m.requests[0]
    assert request.method == "POST"
    assert str(request.url) == "https://api.test/v1/emails/validate"
    assert m.body() == {"email": body["email"]}


def test_suggestion_traz_o_endereco_corrigido() -> None:
    m = mock(json_response(200, TYPO))
    validation = m.sync_client().emails.validate("ana@gmial.com")
    assert validation["reason"] == "likely_typo"
    assert validation["suggestion"] == "ana@gmail.com"


def test_valor_novo_de_result_nao_derruba_o_cliente() -> None:
    body = {**UNDELIVERABLE, "result": "risky", "reason": "disposable_domain", "campo_novo": 1}
    m = mock(json_response(200, body))
    assert m.sync_client().emails.validate("ana@exemplo.com.br") == body


def test_nao_manda_idempotency_key() -> None:
    m = mock(json_response(200, DELIVERABLE))
    m.sync_client().emails.validate("ana@exemplo.com.br")
    assert "idempotency-key" not in m.requests[0].headers


def test_nao_aceita_idempotency_key() -> None:
    # sem argumento idempotency_key: a operação não aceita o header
    m = mock(json_response(200, DELIVERABLE))
    client = m.sync_client()
    with pytest.raises(TypeError):
        client.emails.validate("ana@exemplo.com.br", idempotency_key="x")  # type: ignore[call-arg]


def test_aceita_as_opcoes_por_requisicao() -> None:
    m = mock(json_response(200, DELIVERABLE))
    m.sync_client().emails.validate("ana@exemplo.com.br", max_retries=0, timeout=5.0, extra_headers={"X-Origem": "cadastro"})
    assert m.requests[0].headers["x-origem"] == "cadastro"


def test_422_vira_pinga_error_tipado() -> None:
    m = mock(problem(422, "https://pinga.api.br/errors/validation", errors={"email": ["O email é obrigatório."]}))
    with pytest.raises(PingaError) as info:
        m.sync_client().emails.validate("")
    assert info.value.status == 422
    assert info.value.type == "https://pinga.api.br/errors/validation"
    assert info.value.errors == {"email": ["O email é obrigatório."]}
    assert len(m.requests) == 1


async def test_assincrono() -> None:
    m = mock(json_response(200, TYPO))
    async with m.async_client() as client:
        validation = await client.emails.validate("ana@gmial.com")
    assert validation == TYPO
    assert "idempotency-key" not in m.requests[0].headers
    assert m.body() == {"email": "ana@gmial.com"}


async def test_assincrono_422() -> None:
    m = mock(problem(422, "https://pinga.api.br/errors/validation"))
    with pytest.raises(PingaError) as info:
        await m.async_client().emails.validate("")
    assert info.value.status == 422
