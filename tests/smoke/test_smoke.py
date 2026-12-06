"""Smoke de integração: o SDK de verdade contra uma API de verdade.

Parametrizado por base URL. Sem ``PINGA_SMOKE_BASE_URL``, a suíte é pulada.

Contra a stack de E2E local do monorepo (``e2e/``, API em http://localhost:8080)::

    PINGA_SMOKE_BASE_URL=http://localhost:8080 PINGA_SMOKE_PROVISION=1 pytest tests/smoke

``PINGA_SMOKE_PROVISION=1`` cria um tenant isolado pela fixture ``/internal/test/organizations``, que
só existe na stack de E2E — e o smoke recusa provisionar fora de loopback. Contra qualquer outro
ambiente, passe a chave e o remetente::

    PINGA_SMOKE_BASE_URL=... PINGA_API_KEY=pg_test_... PINGA_SMOKE_FROM=no-reply@seu-dominio \\
    PINGA_SMOKE_TO=sink@seu-dominio pytest tests/smoke

O smoke manda emails de verdade (um envio, um reenvio idempotente e um disparo de tipo de
notificação). Fora da stack local, use um destinatário que você controla.
"""

from __future__ import annotations

import os
import secrets
import time
from dataclasses import dataclass
from typing import Any, Callable, TypeVar
from urllib.parse import urlparse

import httpx
import pytest

from pinga import AsyncPinga, Pinga, PingaError

BASE_URL = (os.environ.get("PINGA_SMOKE_BASE_URL") or "").rstrip("/")
RUN_ID = f"{int(time.time()):x}{secrets.token_hex(2)}"
SLUG = f"sdk_py_smoke_{RUN_ID}"

pytestmark = pytest.mark.skipif(not BASE_URL, reason="defina PINGA_SMOKE_BASE_URL para rodar o smoke")

T = TypeVar("T")


@dataclass
class Tenant:
    api_key: str
    sender: str
    to: str


def _provision() -> Tenant:
    host = urlparse(BASE_URL).hostname
    if host not in ("localhost", "127.0.0.1", "::1"):
        raise RuntimeError(f"PINGA_SMOKE_PROVISION só roda contra loopback, não contra {host}")
    response = httpx.post(
        f"{BASE_URL}/internal/test/organizations",
        json={"name": f"SDK py smoke {RUN_ID}", "slug": f"sdk-py-smoke-{RUN_ID}", "plan": "growth"},
        timeout=30,
    )
    if response.status_code != 201:
        raise RuntimeError(f"Provisionamento falhou: {response.status_code}")
    body = response.json()
    return Tenant(body["api_key"]["plaintext"], body["org"]["default_sender_email"], f"sdk-py-smoke-{RUN_ID}@example.com")


@pytest.fixture(scope="module")
def tenant() -> Tenant:
    if os.environ.get("PINGA_SMOKE_PROVISION") == "1":
        return _provision()
    api_key, sender, to = (os.environ.get(k) for k in ("PINGA_API_KEY", "PINGA_SMOKE_FROM", "PINGA_SMOKE_TO"))
    if not (api_key and sender and to):
        raise RuntimeError("Sem PINGA_SMOKE_PROVISION=1, defina PINGA_API_KEY, PINGA_SMOKE_FROM e PINGA_SMOKE_TO.")
    return Tenant(api_key, sender, to)


@pytest.fixture(scope="module")
def pinga(tenant: Tenant) -> Pinga:
    return Pinga(api_key=tenant.api_key, base_url=BASE_URL)


@pytest.fixture(scope="module")
def template_id(pinga: Pinga, tenant: Tenant) -> str:
    created = pinga.templates.create(
        {
            "slug": SLUG,
            "name": f"SDK py smoke {RUN_ID}",
            "from_address": tenant.sender,
            "subject": "Oi {{ nome }}",
            "body": "<p>Oi {{ nome }}, este é o smoke do SDK Python.</p>",
        }
    )
    return created["id"]


def _wait_for(label: str, read: Callable[[], T], done: Callable[[T], bool], timeout: float = 30) -> T:
    deadline = time.monotonic() + timeout
    while True:
        value = read()
        if done(value):
            return value
        if time.monotonic() > deadline:
            raise AssertionError(f"Tempo esgotado esperando {label}: {value!r}")
        time.sleep(0.5)


def test_cria_e_publica_template(pinga: Pinga, template_id: str) -> None:
    pinga.templates.update(template_id, {"subject": "Olá {{ nome }}"})
    published = pinga.templates.publish(template_id, {"change_summary": "smoke"})
    assert published["id"] == template_id
    assert pinga.templates.get_by_slug(SLUG)["id"] == template_id
    versions = sorted(v["version"] for v in pinga.templates.list_versions(template_id, {"limit": 1}) if "version" in v)
    assert versions == [1, 2]


def test_envia_com_idempotencia_e_acompanha(pinga: Pinga, tenant: Tenant, template_id: str) -> None:
    params: Any = {
        "template": {"slug": SLUG},
        "recipient": {"email": tenant.to, "name": "Smoke"},
        "variables": {"nome": "Smoke"},
        "category": "transactional",
    }
    key = f"sdk-py-smoke-{RUN_ID}"
    first = pinga.emails.send(params, idempotency_key=key)
    replay = pinga.emails.send(params, idempotency_key=key)
    assert replay["delivery_id"] == first["delivery_id"]

    delivery = _wait_for(
        "a entrega sair da fila", lambda: pinga.deliveries.get(first["delivery_id"]), lambda d: d.get("status") != "queued"
    )
    assert delivery.get("status") in ("sent", "delivered")
    page = pinga.deliveries.list({"recipient_email": tenant.to, "limit": 10})
    assert first["delivery_id"] in [d["id"] for d in page.data]


def test_dispara_tipo_de_notificacao(pinga: Pinga, tenant: Tenant, template_id: str) -> None:
    type_slug = f"sdk-py-smoke-{RUN_ID}"
    pinga.notifications.create(
        {
            "slug": type_slug,
            "name": "SDK py smoke",
            "is_active": True,
            "channels": [{"channel": "email", "template_id": template_id}],
        }  # type: ignore[list-item]
    )
    assert pinga.notifications.trigger(type_slug, {"recipient": {"email": tenant.to}, "variables": {"nome": "Smoke"}})
    assert type_slug in [t["slug"] for t in pinga.notifications.list()]


def test_supressoes(pinga: Pinga) -> None:
    email = f"suprimido-{RUN_ID}@example.com"
    pinga.suppressions.create({"email": email, "reason": "manual"})
    assert email in [s["email"] for s in pinga.suppressions.list({"search": email}).data]
    pinga.suppressions.delete(email)


def test_webhooks(pinga: Pinga) -> None:
    created = pinga.webhooks.create({"url": f"https://example.com/sdk-py-smoke/{RUN_ID}", "events": ["email.delivered"]})
    assert created["secret"].startswith("whsec_")
    webhook_id = created["webhook"]["id"]
    assert pinga.webhooks.get(webhook_id)["webhook"]["id"] == webhook_id
    pinga.webhooks.delete(webhook_id)


def test_problem_details(pinga: Pinga) -> None:
    with pytest.raises(PingaError) as info:
        pinga.templates.get("00000000-0000-7000-8000-000000000000")
    assert info.value.status == 404
    assert info.value.type.startswith("https://pinga.api.br/errors/")
    assert info.value.trace_id


def test_chave_invalida_401_sem_vazar() -> None:
    bad = "pg_test_invalidinvalidinvalidinvalid00"
    with pytest.raises(PingaError) as info:
        Pinga(api_key=bad, base_url=BASE_URL).deliveries.list()
    assert info.value.status == 401
    assert bad not in str(info.value)


async def test_cliente_assincrono(tenant: Tenant) -> None:
    async with AsyncPinga(api_key=tenant.api_key, base_url=BASE_URL) as client:
        page = await client.templates.list({"limit": 5})
        assert isinstance(page.data, list)
        with pytest.raises(PingaError) as info:
            await client.templates.get("00000000-0000-7000-8000-000000000000")
        assert info.value.status == 404
