"""Regras do cliente comuns aos modos síncrono e assíncrono.

Autenticação, idempotência, retentativa, timeout e tratamento de resposta seguem o SDK
TypeScript (pinga-node), que é a referência de comportamento dos SDKs da Pinga.
"""

from __future__ import annotations

import asyncio
import email.utils
import json
import math
import os
import random
import time
import uuid
from dataclasses import dataclass
from datetime import date, datetime
from typing import Any, Mapping, Optional
from urllib.parse import quote

import httpx

from ._errors import PingaError, SdkErrorType, try_parse_json
from ._operations import OPERATIONS
from ._pagination import AsyncPager, SyncPage
from ._version import VERSION

DEFAULT_BASE_URL = "https://api.pinga.api.br"
DEFAULT_TIMEOUT = 30.0
DEFAULT_MAX_RETRIES = 2
_BASE_DELAY = 0.5
_MAX_DELAY = 8.0
#: ``Retry-After`` acima disso não é esperado: o erro sobe para o chamador decidir.
_MAX_RETRY_AFTER = 60.0
_IDEMPOTENCY_IN_PROGRESS = "https://pinga.api.br/errors/idempotency-in-progress"
USER_AGENT = f"pinga-python/{VERSION}"


class _NotGiven:
    def __repr__(self) -> str:
        return "NOT_GIVEN"


NOT_GIVEN: Any = _NotGiven()


@dataclass
class RequestOptions:
    """Opções de uma chamada. Os recursos as recebem como argumentos nomeados."""

    #: Chave de idempotência desta chamada. Prefira uma derivada do seu domínio
    #: (ex.: ``pedido-123-recibo``). Sem ela, o SDK gera uma por chamada e reaproveita a mesma em
    #: todas as retentativas.
    idempotency_key: Optional[str] = None
    max_retries: Optional[int] = None
    #: Tempo máximo de cada tentativa, em segundos.
    timeout: Optional[float] = None
    extra_headers: Optional[Mapping[str, str]] = None


@dataclass
class _Prepared:
    method: str
    url: str
    headers: dict[str, str]
    content: Optional[bytes]
    max_retries: int
    timeout: float


class _BaseClient:
    def __init__(
        self,
        api_key: Optional[str],
        base_url: Optional[str],
        max_retries: Optional[int],
        timeout: Optional[float],
        default_headers: Optional[Mapping[str, str]],
    ) -> None:
        key = api_key or os.environ.get("PINGA_API_KEY") or None
        if not key:
            raise ValueError("API key ausente: passe `api_key` ao criar o cliente ou defina PINGA_API_KEY.")
        self.__api_key = key
        self.base_url = (base_url or os.environ.get("PINGA_BASE_URL") or DEFAULT_BASE_URL).rstrip("/")
        self.max_retries = DEFAULT_MAX_RETRIES if max_retries is None else max_retries
        self.timeout = DEFAULT_TIMEOUT if timeout is None else timeout
        self._default_headers = dict(default_headers or {})

    def __repr__(self) -> str:
        # A API key nunca aparece em repr, log ou mensagem de erro.
        return f"{type(self).__name__}(base_url={self.base_url!r})"

    def _prepare(
        self,
        operation_id: str,
        path: Optional[Mapping[str, Any]],
        query: Optional[Mapping[str, Any]],
        body: Any,
        options: RequestOptions,
    ) -> _Prepared:
        spec = OPERATIONS[operation_id]
        if options.idempotency_key is not None and not spec.idempotent:
            raise TypeError(f"A operação {operation_id} não aceita Idempotency-Key.")

        headers: dict[str, str] = {
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        }
        headers.update(self._default_headers)
        headers.update(options.extra_headers or {})
        _set_header(headers, "Authorization", f"Bearer {self.__api_key}")
        # Uma chave por chamada lógica, decidida antes do laço: toda retentativa reusa a mesma, e é
        # isso que impede o reenvio de virar um segundo email.
        if spec.idempotent:
            _set_header(headers, "Idempotency-Key", options.idempotency_key or str(uuid.uuid4()))
        content: Optional[bytes] = None
        if body is not None and body is not NOT_GIVEN:
            _set_header(headers, "Content-Type", "application/json")
            content = json.dumps(body, default=_json_default, ensure_ascii=False).encode("utf-8")

        retryable = spec.method == "GET" or spec.idempotent
        max_retries = max(0, self.max_retries if options.max_retries is None else options.max_retries) if retryable else 0
        return _Prepared(
            method=spec.method,
            url=self._build_url(spec.path, path or {}, query),
            headers=headers,
            content=content,
            max_retries=max_retries,
            timeout=self.timeout if options.timeout is None else options.timeout,
        )

    def _build_url(self, template: str, path_params: Mapping[str, Any], query: Optional[Mapping[str, Any]]) -> str:
        out = []
        rest = template
        while "{" in rest:
            before, _, after = rest.partition("{")
            name, _, rest = after.partition("}")
            value = path_params.get(name)
            if value is None or value == "":
                raise TypeError(f"Parâmetro de path ausente: {name}")
            out.append(before)
            out.append(quote(str(value), safe=""))
        out.append(rest)
        pairs: list[tuple[str, str | int | float | bool | None]] = []
        for key, raw in (query or {}).items():
            if raw is None or raw is NOT_GIVEN:
                continue
            values = raw if isinstance(raw, (list, tuple)) else [raw]
            pairs.extend((key, _query_value(v)) for v in values)
        qs = str(httpx.QueryParams(pairs))
        return f"{self.base_url}{''.join(out)}{'?' + qs if qs else ''}"

    @staticmethod
    def _connection_error(exc: httpx.HTTPError, timeout: float) -> PingaError:
        if isinstance(exc, httpx.TimeoutException):
            return PingaError(status=0, type=SdkErrorType.TIMEOUT, title=f"Sem resposta em {timeout:g} s")
        return PingaError(status=0, type=SdkErrorType.CONNECTION, title="Falha de conexão com a API", detail=str(exc) or None)

    @staticmethod
    def _handle(response: httpx.Response, attempt: int, can_retry: bool) -> tuple[Any, Optional[float], Optional[PingaError]]:
        """Devolve (valor, espera, erro): espera não-nula significa retentar."""
        text = response.text
        if response.is_success:
            return _parse_success(response, text), None, None
        error = PingaError.from_response(response.status_code, response.reason_phrase, response.headers, text)
        if can_retry and _should_retry(error):
            retry_after = parse_retry_after(response.headers.get("Retry-After"))
            if retry_after is None or retry_after <= _MAX_RETRY_AFTER:
                return None, retry_after if retry_after is not None else backoff(attempt), error
        return None, None, error


def _set_header(headers: dict[str, str], name: str, value: str) -> None:
    for existing in [k for k in headers if k.lower() == name.lower()]:
        del headers[existing]
    headers[name] = value


def _query_value(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return str(value)


def _json_default(value: Any) -> Any:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    raise TypeError(f"Objeto do tipo {type(value).__name__} não é serializável em JSON")


def _parse_success(response: httpx.Response, text: str) -> Any:
    if response.status_code == 204 or not text:
        return None
    parsed = try_parse_json(text)
    if parsed is None and text.strip() != "null":
        raise PingaError(
            status=response.status_code,
            type=SdkErrorType.INVALID_RESPONSE,
            title="Resposta da API não é JSON válido",
            headers=response.headers,
            body=text[:500],
        )
    return parsed


def _should_retry(error: PingaError) -> bool:
    if error.status == 429 or error.status >= 500:
        return True
    # A primeira tentativa com esta chave ainda está em andamento no servidor: esperar e repetir
    # devolve a resposta dela, sem segundo efeito.
    return error.status == 409 and error.type == _IDEMPOTENCY_IN_PROGRESS


def backoff(attempt: int) -> float:
    """Backoff exponencial com jitter, em segundos: metade fixa, metade aleatória."""
    ceiling: float = min(_MAX_DELAY, _BASE_DELAY * 2.0**attempt)
    return ceiling / 2 + random.random() * (ceiling / 2)


def parse_retry_after(value: Optional[str]) -> Optional[float]:
    """``Retry-After`` em segundos ou como data HTTP. Devolve segundos."""
    if not value:
        return None
    trimmed = value.strip()
    try:
        seconds = float(trimmed)
    except ValueError:
        seconds = None
    if seconds is not None:
        return math.ceil(seconds * 1000) / 1000 if seconds >= 0 and math.isfinite(seconds) else None
    try:
        parsed = email.utils.parsedate_to_datetime(trimmed)
    except (TypeError, ValueError):
        return None
    if parsed is None:
        return None
    return max(0.0, float(parsed.timestamp()) - time.time())


# Pontos de espera isolados para os testes poderem substituí-los.
def _sleep(seconds: float) -> None:
    time.sleep(seconds)


async def _async_sleep(seconds: float) -> None:
    await asyncio.sleep(seconds)


class SyncHttpClient(_BaseClient):
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.Client] = None,
    ) -> None:
        super().__init__(api_key, base_url, max_retries, timeout, default_headers)
        self._owns_client = http_client is None
        self._client = http_client or httpx.Client()

    def close(self) -> None:
        if self._owns_client:
            self._client.close()

    def _request(
        self,
        operation_id: str,
        *,
        path: Optional[Mapping[str, Any]] = None,
        query: Optional[Mapping[str, Any]] = None,
        body: Any = None,
        options: RequestOptions,
    ) -> Any:
        prepared = self._prepare(operation_id, path, query, body, options)
        attempt = 0
        while True:
            can_retry = attempt < prepared.max_retries
            try:
                response = self._client.request(
                    prepared.method,
                    prepared.url,
                    headers=prepared.headers,
                    content=prepared.content,
                    timeout=prepared.timeout,
                )
            except httpx.HTTPError as exc:
                if can_retry:
                    _sleep(backoff(attempt))
                    attempt += 1
                    continue
                raise self._connection_error(exc, prepared.timeout) from None
            value, wait, error = self._handle(response, attempt, can_retry)
            if wait is not None:
                _sleep(wait)
                attempt += 1
                continue
            if error is not None:
                raise error
            return value

    def _paginate(
        self,
        operation_id: str,
        *,
        path: Optional[Mapping[str, Any]] = None,
        query: Optional[Mapping[str, Any]] = None,
        options: RequestOptions,
    ) -> SyncPage[Any]:
        rest = dict(query or {})
        cursor = rest.pop("cursor", None)

        def fetch(next_cursor: Optional[str]) -> dict[str, Any]:
            return self._request(operation_id, path=path, query={**rest, "cursor": next_cursor}, options=options)  # type: ignore[no-any-return]

        return SyncPage(fetch(cursor), fetch)


class AsyncHttpClient(_BaseClient):
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        super().__init__(api_key, base_url, max_retries, timeout, default_headers)
        self._owns_client = http_client is None
        self._client = http_client or httpx.AsyncClient()

    async def close(self) -> None:
        if self._owns_client:
            await self._client.aclose()

    async def _request(
        self,
        operation_id: str,
        *,
        path: Optional[Mapping[str, Any]] = None,
        query: Optional[Mapping[str, Any]] = None,
        body: Any = None,
        options: RequestOptions,
    ) -> Any:
        prepared = self._prepare(operation_id, path, query, body, options)
        attempt = 0
        while True:
            can_retry = attempt < prepared.max_retries
            try:
                response = await self._client.request(
                    prepared.method,
                    prepared.url,
                    headers=prepared.headers,
                    content=prepared.content,
                    timeout=prepared.timeout,
                )
            except httpx.HTTPError as exc:
                if can_retry:
                    await _async_sleep(backoff(attempt))
                    attempt += 1
                    continue
                raise self._connection_error(exc, prepared.timeout) from None
            value, wait, error = self._handle(response, attempt, can_retry)
            if wait is not None:
                await _async_sleep(wait)
                attempt += 1
                continue
            if error is not None:
                raise error
            return value

    def _paginate(
        self,
        operation_id: str,
        *,
        path: Optional[Mapping[str, Any]] = None,
        query: Optional[Mapping[str, Any]] = None,
        options: RequestOptions,
    ) -> AsyncPager[Any]:
        rest = dict(query or {})
        cursor = rest.pop("cursor", None)

        async def fetch(next_cursor: Optional[str]) -> dict[str, Any]:
            return await self._request(operation_id, path=path, query={**rest, "cursor": next_cursor}, options=options)  # type: ignore[no-any-return]

        return AsyncPager(fetch, cursor)
