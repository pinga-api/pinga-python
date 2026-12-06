from __future__ import annotations

import hashlib
import hmac
import json
import time

import pytest

from pinga import PingaWebhookVerificationError, construct_webhook_event, verify_webhook_signature
from pinga.resources._sync import Webhooks

SECRET = "whsec_segredo_atual"
OLD = "whsec_segredo_antigo"
EVENT = {"id": "evt_1", "type": "email.delivered", "created_at": "2026-12-05T00:00:00Z", "data": {"delivery": None}, "novo": 1}
PAYLOAD = json.dumps(EVENT, separators=(",", ":"))


def sign(payload: str, secret: str, t: int) -> str:
    return hmac.new(secret.encode(), f"{t}.{payload}".encode(), hashlib.sha256).hexdigest()


def header(payload: str = PAYLOAD, secret: str = SECRET, t: int | None = None) -> str:
    t = int(time.time()) if t is None else t
    return f"t={t},v1={sign(payload, secret, t)}"


def test_assinatura_valida() -> None:
    assert verify_webhook_signature(payload=PAYLOAD, signature=header(), secret=SECRET)
    event = construct_webhook_event(payload=PAYLOAD.encode(), signature=header(), secret=SECRET)
    assert event["type"] == "email.delivered"
    assert event["novo"] == 1  # type: ignore[typeddict-item]


def test_corpo_alterado_falha() -> None:
    with pytest.raises(PingaWebhookVerificationError) as info:
        construct_webhook_event(payload=PAYLOAD + " ", signature=header(), secret=SECRET)
    assert info.value.reason == "signature_mismatch"
    assert SECRET not in str(info.value)


def test_rotacao_aceita_mais_de_um_segredo() -> None:
    signed_old = header(secret=OLD)
    assert verify_webhook_signature(payload=PAYLOAD, signature=signed_old, secret=[SECRET, OLD])
    assert not verify_webhook_signature(payload=PAYLOAD, signature=signed_old, secret=SECRET)


def test_varios_v1_no_header() -> None:
    t = int(time.time())
    value = f"t={t},v1={'0' * 64},v1={sign(PAYLOAD, SECRET, t)},v2=ignorado"
    assert verify_webhook_signature(payload=PAYLOAD, signature=value, secret=SECRET)


def test_tolerancia_de_5_minutos() -> None:
    now = 1_800_000_000
    assert verify_webhook_signature(payload=PAYLOAD, signature=header(t=now - 300), secret=SECRET, now=now)
    with pytest.raises(PingaWebhookVerificationError) as info:
        construct_webhook_event(payload=PAYLOAD, signature=header(t=now - 301), secret=SECRET, now=now)
    assert info.value.reason == "timestamp_out_of_tolerance"
    assert verify_webhook_signature(payload=PAYLOAD, signature=header(t=now - 600), secret=SECRET, now=now, tolerance_seconds=900)


@pytest.mark.parametrize(
    ("signature", "reason"),
    [
        (None, "missing_signature"),
        ("", "missing_signature"),
        ("lixo", "malformed_signature"),
        ("t=1,v1=zz", "malformed_signature"),
    ],
)
def test_header_ausente_ou_malformado(signature: str | None, reason: str) -> None:
    with pytest.raises(PingaWebhookVerificationError) as info:
        construct_webhook_event(payload=PAYLOAD, signature=signature, secret=SECRET)
    assert info.value.reason == reason


def test_sem_segredo() -> None:
    with pytest.raises(TypeError):
        verify_webhook_signature(payload=PAYLOAD, signature=header(), secret=["", ""])


def test_compara_em_tempo_constante(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[int] = []
    original = hmac.compare_digest

    def spy(a: bytes, b: bytes) -> bool:
        calls.append(1)
        return original(a, b)

    monkeypatch.setattr(hmac, "compare_digest", spy)
    assert verify_webhook_signature(payload=PAYLOAD, signature=header(), secret=[SECRET, OLD])
    # Confere todas as combinações, mesmo depois de achar a certa.
    assert len(calls) == 2


def test_atalhos_no_recurso() -> None:
    assert Webhooks.verify_signature(payload=PAYLOAD, signature=header(), secret=SECRET)
    assert Webhooks.construct_event(payload=PAYLOAD, signature=header(), secret=SECRET)["id"] == "evt_1"
