from __future__ import annotations

from types import TracebackType
from typing import Mapping, Optional

import httpx

from ._core import AsyncHttpClient, SyncHttpClient
from .resources import _async, _sync


class Pinga:
    """Cliente síncrono da API da Pinga.

    ```python
    from pinga import Pinga

    pinga = Pinga()  # lê PINGA_API_KEY
    pinga.emails.send({...}, idempotency_key="pedido-42")
    for delivery in pinga.deliveries.list({"status": "bounced"}):
        ...
    ```
    """

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.Client] = None,
    ) -> None:
        """
        :param api_key: ``pg_live_...`` ou ``pg_test_...``. Padrão: ``PINGA_API_KEY`` do ambiente.
        :param base_url: Padrão ``https://api.pinga.api.br``, ou ``PINGA_BASE_URL`` do ambiente.
        :param max_retries: Retentativas automáticas por chamada (padrão 2). Só para operação idempotente.
        :param timeout: Tempo máximo de cada tentativa, em segundos (padrão 30).
        :param default_headers: Headers enviados em toda requisição.
        :param http_client: ``httpx.Client`` próprio (proxy, transporte de teste). Fechá-lo fica com você.
        """
        self._http = SyncHttpClient(api_key, base_url, max_retries, timeout, default_headers, http_client)
        self.emails = _sync.Emails(self._http)
        self.notifications = _sync.Notifications(self._http)
        self.templates = _sync.Templates(self._http)
        self.deliveries = _sync.Deliveries(self._http)
        self.webhooks = _sync.Webhooks(self._http)
        self.suppressions = _sync.Suppressions(self._http)

    @property
    def base_url(self) -> str:
        return self._http.base_url

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> "Pinga":
        return self

    def __exit__(
        self, exc_type: Optional[type[BaseException]], exc: Optional[BaseException], tb: Optional[TracebackType]
    ) -> None:
        self.close()

    def __repr__(self) -> str:
        return f"Pinga(base_url={self.base_url!r})"


class AsyncPinga:
    """Cliente assíncrono da API da Pinga. Mesma superfície de ``Pinga``, com ``await``.

    ```python
    async with AsyncPinga() as pinga:
        await pinga.emails.send({...})
        async for delivery in pinga.deliveries.list({"status": "bounced"}):
            ...
    ```
    """

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        self._http = AsyncHttpClient(api_key, base_url, max_retries, timeout, default_headers, http_client)
        self.emails = _async.Emails(self._http)
        self.notifications = _async.Notifications(self._http)
        self.templates = _async.Templates(self._http)
        self.deliveries = _async.Deliveries(self._http)
        self.webhooks = _async.Webhooks(self._http)
        self.suppressions = _async.Suppressions(self._http)

    @property
    def base_url(self) -> str:
        return self._http.base_url

    async def close(self) -> None:
        await self._http.close()

    async def __aenter__(self) -> "AsyncPinga":
        return self

    async def __aexit__(
        self, exc_type: Optional[type[BaseException]], exc: Optional[BaseException], tb: Optional[TracebackType]
    ) -> None:
        await self.close()

    def __repr__(self) -> str:
        return f"AsyncPinga(base_url={self.base_url!r})"
