from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime

import httpx
import pytest

from pinga import VERSION, Pinga, PingaError, SdkErrorType
from pinga._core import backoff, parse_retry_after

from .conftest import API_KEY, json_response, mock, problem

SENT = {"delivery_id": "0192f4ef-9c11-7c80-8f43-3a8eabea5d50", "status": "queued"}
PARAMS = {"from": {"address": "oi@exemplo.com"}, "to": {"address": "ana@exemplo.com"}, "subject": "Oi", "html": "<p>Oi</p>"}
UUID = re.compile(r"^[0-9a-f-]{36}$")


class TestAutenticacaoEIdentificacao:
    def test_manda_bearer_e_user_agent(self) -> None:
        m = mock(json_response(202, SENT))
        result = m.sync_client().emails.send(PARAMS)  # type: ignore[arg-type]

        assert result == SENT
        request = m.requests[0]
        assert request.method == "POST"
        assert str(request.url) == "https://api.test/v1/emails"
        assert request.headers["authorization"] == f"Bearer {API_KEY}"
        assert request.headers["user-agent"] == f"pinga-python/{VERSION}"
        assert request.headers["content-type"] == "application/json"
        assert m.body() == PARAMS

    def test_le_chave_e_base_url_do_ambiente(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("PINGA_API_KEY", "pg_live_fromenv0000000000000000000000")
        monkeypatch.setenv("PINGA_BASE_URL", "http://localhost:5004/")
        m = mock(json_response(202, SENT))
        Pinga(http_client=httpx.Client(transport=httpx.MockTransport(m.handle))).emails.send(PARAMS)  # type: ignore[arg-type]
        assert m.requests[0].headers["authorization"] == "Bearer pg_live_fromenv0000000000000000000000"
        assert str(m.requests[0].url) == "http://localhost:5004/v1/emails"

    def test_recusa_cliente_sem_chave(self) -> None:
        with pytest.raises(ValueError, match="PINGA_API_KEY"):
            Pinga()

    def test_headers_da_chamada_nao_sobrescrevem_autorizacao(self) -> None:
        m = mock(json_response(202, SENT))
        m.sync_client().emails.send(PARAMS, extra_headers={"authorization": "Bearer outra"})  # type: ignore[arg-type]
        assert m.requests[0].headers.get_list("authorization") == [f"Bearer {API_KEY}"]

    def test_serializa_query_e_omite_vazios(self) -> None:
        m = mock(json_response(202, SENT))
        client = m.sync_client()
        client.emails.send(PARAMS, test=True)  # type: ignore[arg-type]
        client.emails.send(PARAMS)  # type: ignore[arg-type]
        assert m.requests[0].url.query == b"test=true"
        assert m.requests[1].url.query == b""

    def test_codifica_parametros_de_path(self) -> None:
        m = mock(httpx.Response(204))
        m.sync_client().suppressions.delete("ana+teste@exemplo.com")
        assert m.requests[0].url.raw_path == b"/v1/suppressions/ana%2Bteste%40exemplo.com"

    def test_recusa_path_vazio(self) -> None:
        with pytest.raises(TypeError, match="id"):
            mock(json_response(200, {})).sync_client().templates.get("")

    def test_datas_na_query_viram_iso(self) -> None:
        m = mock(json_response(200, {"data": [], "has_more": False}))
        m.sync_client().deliveries.list({"created_after": datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc), "limit": 5})
        assert m.requests[0].url.params["created_after"] == "2026-01-02T03:04:05+00:00"
        assert m.requests[0].url.params["limit"] == "5"

    def test_repr_nunca_mostra_a_chave(self) -> None:
        client = mock().sync_client()
        assert API_KEY not in repr(client)
        assert API_KEY not in repr(client._http)
        assert API_KEY not in str(vars(client))


class TestIdempotencia:
    def test_usa_a_chave_do_chamador(self) -> None:
        m = mock(json_response(202, SENT))
        m.sync_client().emails.send(PARAMS, idempotency_key="pedido-42-recibo")  # type: ignore[arg-type]
        assert m.requests[0].headers["idempotency-key"] == "pedido-42-recibo"

    def test_gera_uma_chave_por_chamada_logica(self) -> None:
        m = mock(json_response(202, SENT))
        client = m.sync_client()
        client.emails.send(PARAMS)  # type: ignore[arg-type]
        client.emails.send(PARAMS)  # type: ignore[arg-type]
        a, b = (r.headers["idempotency-key"] for r in m.requests)
        assert UUID.match(a) and UUID.match(b)
        assert a != b

    def test_reusa_a_mesma_chave_nas_retentativas(self, sleeps: list[float]) -> None:
        m = mock(problem(503, "about:blank"), httpx.ConnectError("caiu"), json_response(202, SENT))
        assert m.sync_client().emails.send(PARAMS) == SENT  # type: ignore[arg-type]
        keys = {r.headers["idempotency-key"] for r in m.requests}
        assert len(m.requests) == 3
        assert len(keys) == 1

    def test_nao_manda_chave_em_operacao_sem_idempotencia(self) -> None:
        m = mock(json_response(201, {"id": "s"}))
        m.sync_client().suppressions.create({"email": "a@b.com", "reason": "manual"})
        assert "idempotency-key" not in m.requests[0].headers

    def test_recusa_chave_em_operacao_que_nao_aceita(self) -> None:
        client = mock().sync_client()
        with pytest.raises(TypeError, match="não aceita Idempotency-Key"):
            client._http._request("createWebhook", body={}, options=__import__("pinga").RequestOptions(idempotency_key="x"))


class TestRetentativa:
    def test_429_respeita_retry_after(self, sleeps: list[float]) -> None:
        m = mock(
            problem(
                429,
                "https://pinga.api.br/errors/rate-limited",
            ),
            json_response(202, SENT),
        )
        m.replies[0].headers["Retry-After"] = "3"
        m.sync_client().emails.send(PARAMS)  # type: ignore[arg-type]
        assert sleeps == [3.0]

    def test_5xx_e_rede_com_backoff(self, sleeps: list[float]) -> None:
        m = mock(problem(500, "about:blank"), httpx.ReadError("x"), json_response(200, {"id": "d"}))
        m.sync_client(max_retries=3).deliveries.get("d")
        assert len(sleeps) == 2
        assert 0.25 <= sleeps[0] <= 0.5
        assert 0.5 <= sleeps[1] <= 1.0

    def test_esgota_e_lanca_o_ultimo_erro(self, sleeps: list[float]) -> None:
        m = mock(problem(502, "about:blank"))
        with pytest.raises(PingaError) as info:
            m.sync_client().deliveries.get("d")
        assert info.value.status == 502
        assert len(m.requests) == 3  # 1 + max_retries (2)

    def test_nao_retenta_escrita_sem_idempotencia(self, sleeps: list[float]) -> None:
        m = mock(problem(503, "about:blank"))
        with pytest.raises(PingaError):
            m.sync_client().webhooks.create({"url": "https://x", "events": ["email.delivered"]})
        assert len(m.requests) == 1
        assert sleeps == []

    def test_nao_retenta_4xx(self, sleeps: list[float]) -> None:
        m = mock(problem(422, "https://pinga.api.br/errors/validation"))
        with pytest.raises(PingaError):
            m.sync_client().emails.send(PARAMS)  # type: ignore[arg-type]
        assert len(m.requests) == 1

    def test_retenta_409_de_idempotencia_em_andamento(self, sleeps: list[float]) -> None:
        m = mock(problem(409, "https://pinga.api.br/errors/idempotency-in-progress"), json_response(202, SENT))
        assert m.sync_client().emails.send(PARAMS) == SENT  # type: ignore[arg-type]
        assert len(m.requests) == 2

    def test_retry_after_longo_demais_nao_espera(self, sleeps: list[float]) -> None:
        m = mock(problem(429, "about:blank"))
        m.replies[0].headers["Retry-After"] = "120"
        with pytest.raises(PingaError) as info:
            m.sync_client().deliveries.get("d")
        assert info.value.status == 429
        assert sleeps == []

    def test_max_retries_zero_por_chamada(self, sleeps: list[float]) -> None:
        m = mock(problem(503, "about:blank"))
        with pytest.raises(PingaError):
            m.sync_client().deliveries.get("d", max_retries=0)
        assert len(m.requests) == 1

    def test_falha_de_rede_vira_connection_error(self, sleeps: list[float]) -> None:
        m = mock(httpx.ConnectError("recusada"))
        with pytest.raises(PingaError) as info:
            m.sync_client(max_retries=0).deliveries.get("d")
        assert info.value.status == 0
        assert info.value.type == SdkErrorType.CONNECTION

    def test_timeout_vira_timeout(self, sleeps: list[float]) -> None:
        m = mock(httpx.ReadTimeout("lento"))
        with pytest.raises(PingaError) as info:
            m.sync_client(max_retries=0).deliveries.get("d")
        assert info.value.type == SdkErrorType.TIMEOUT

    def test_backoff_cresce_e_tem_teto(self) -> None:
        for attempt, ceiling in [(0, 0.5), (1, 1.0), (2, 2.0), (10, 8.0)]:
            value = backoff(attempt)
            assert ceiling / 2 <= value <= ceiling

    def test_parse_retry_after(self) -> None:
        assert parse_retry_after(None) is None
        assert parse_retry_after("2") == 2.0
        assert parse_retry_after("1.5") == 1.5
        assert parse_retry_after("lixo") is None
        future = format_datetime(datetime.now(timezone.utc) + timedelta(seconds=30), usegmt=True)
        value = parse_retry_after(future)
        assert value is not None and 25 <= value <= 31
        past = format_datetime(datetime.now(timezone.utc) - timedelta(seconds=30), usegmt=True)
        assert parse_retry_after(past) == 0.0


class TestRespostas:
    def test_campo_desconhecido_e_preservado_sem_erro(self) -> None:
        m = mock(json_response(202, {**SENT, "campo_novo": {"x": 1}}))
        result = m.sync_client().emails.send(PARAMS)  # type: ignore[arg-type]
        assert result["delivery_id"] == SENT["delivery_id"]
        assert result["campo_novo"] == {"x": 1}  # type: ignore[typeddict-item]

    def test_204_devolve_none(self) -> None:
        assert mock(httpx.Response(204)).sync_client().webhooks.delete("w") is None

    def test_2xx_com_corpo_invalido(self) -> None:
        m = mock(httpx.Response(200, text="<html>"))
        with pytest.raises(PingaError) as info:
            m.sync_client().deliveries.get("d")
        assert info.value.type == SdkErrorType.INVALID_RESPONSE


class TestErros:
    def test_problem_details(self) -> None:
        body_extra = {
            "detail": "Faltam variáveis",
            "errors": {"recipient.email": ["obrigatório"]},
            "variable_errors": [{"name": "nome", "reason": "missing"}],
            "error": "template_variables_missing",
            "instance": "/v1/emails",
        }
        m = mock(problem(422, "https://pinga.api.br/errors/validation", **body_extra))
        with pytest.raises(PingaError) as info:
            m.sync_client().emails.send(PARAMS)  # type: ignore[arg-type]
        e = info.value
        assert e.status == 422
        assert e.type == "https://pinga.api.br/errors/validation"
        assert e.title == "Erro"
        assert e.detail == "Faltam variáveis"
        assert e.trace_id == "00-trace-01"
        assert e.errors == {"recipient.email": ["obrigatório"]}
        assert e.variable_errors == [{"name": "nome", "reason": "missing"}]
        assert e.code == "template_variables_missing"
        assert e.instance == "/v1/emails"
        assert str(e) == "422 Erro: Faltam variáveis"

    def test_corpo_nao_json(self) -> None:
        m = mock(httpx.Response(502, text="Bad Gateway do proxy"))
        with pytest.raises(PingaError) as info:
            m.sync_client(max_retries=0).deliveries.get("d")
        assert info.value.type == "about:blank"
        assert info.value.detail == "Bad Gateway do proxy"
        assert info.value.title == "Bad Gateway"

    def test_chave_nunca_aparece_no_erro(self, sleeps: list[float]) -> None:
        m = mock(problem(401, "https://pinga.api.br/errors/unauthorized"))
        with pytest.raises(PingaError) as info:
            m.sync_client().deliveries.get("d")
        assert API_KEY not in str(info.value)
        assert API_KEY not in repr(info.value)
        m2 = mock(httpx.ConnectError("falhou"))
        with pytest.raises(PingaError) as info2:
            m2.sync_client(max_retries=0).deliveries.get("d")
        assert API_KEY not in str(info2.value)
