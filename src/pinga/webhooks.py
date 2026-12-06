"""Verificação de ``X-Webhook-Signature`` (``t=<unix>,v1=<hmac-sha256 hex>``).

A assinatura é o HMAC-SHA256 de ``{t}.{corpo bruto}`` com o segredo do webhook. A comparação usa
``hmac.compare_digest``, em tempo constante.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import re
import time
from datetime import datetime
from typing import Any, Literal, Optional, Sequence, Union

from .types import WebhookEvent

#: Tolerância padrão entre o ``t`` da assinatura e o relógio local: 5 minutos.
DEFAULT_WEBHOOK_TOLERANCE_SECONDS = 300

WebhookVerificationFailure = Literal[
    "missing_signature", "malformed_signature", "timestamp_out_of_tolerance", "signature_mismatch"
]

_MESSAGES: dict[str, str] = {
    "missing_signature": "Header X-Webhook-Signature ausente",
    "malformed_signature": "Header X-Webhook-Signature malformado: esperado t=<unix>,v1=<hex>",
    "timestamp_out_of_tolerance": "Timestamp da assinatura fora da tolerância (possível replay)",
    "signature_mismatch": "Assinatura não confere com nenhum dos segredos",
}

_HEX64 = re.compile(r"^[0-9a-fA-F]{64}$")
_DIGITS = re.compile(r"^\d+$")

Payload = Union[str, bytes, bytearray, memoryview]
Secret = Union[str, Sequence[str]]


class PingaWebhookVerificationError(Exception):
    """A assinatura não confere. ``reason`` diz por quê; nunca carrega o segredo."""

    def __init__(self, reason: WebhookVerificationFailure) -> None:
        self.reason: WebhookVerificationFailure = reason
        super().__init__(_MESSAGES[reason])


def verify_webhook_signature(
    *,
    payload: Payload,
    signature: Optional[str],
    secret: Secret,
    tolerance_seconds: Optional[float] = None,
    now: Union[datetime, float, None] = None,
) -> bool:
    """``True`` se a assinatura confere com algum dos segredos dentro da tolerância."""
    return _check(payload, signature, secret, tolerance_seconds, now) is None


def construct_webhook_event(
    *,
    payload: Payload,
    signature: Optional[str],
    secret: Secret,
    tolerance_seconds: Optional[float] = None,
    now: Union[datetime, float, None] = None,
) -> WebhookEvent:
    """Verifica a assinatura e devolve o evento já interpretado.

    Lança ``PingaWebhookVerificationError`` quando não confere. Durante uma rotação, passe os dois
    segredos: ``secret=[novo, antigo]``.
    """
    failure = _check(payload, signature, secret, tolerance_seconds, now)
    if failure is not None:
        raise PingaWebhookVerificationError(failure)
    event: WebhookEvent = json.loads(_to_bytes(payload))
    return event


def _check(
    payload: Payload,
    signature: Optional[str],
    secret: Secret,
    tolerance_seconds: Optional[float],
    now: Union[datetime, float, None],
) -> Optional[WebhookVerificationFailure]:
    if not signature:
        return "missing_signature"
    parsed = _parse_signature_header(signature)
    if parsed is None:
        return "malformed_signature"
    timestamp, signatures = parsed

    tolerance = DEFAULT_WEBHOOK_TOLERANCE_SECONDS if tolerance_seconds is None else tolerance_seconds
    now_seconds = time.time() if now is None else (now.timestamp() if isinstance(now, datetime) else float(now))
    if abs(now_seconds - timestamp) > tolerance:
        return "timestamp_out_of_tolerance"

    secrets = [s for s in ([secret] if isinstance(secret, str) else list(secret)) if s]
    if not secrets:
        raise TypeError("Nenhum segredo de webhook informado.")

    signed = f"{timestamp}.".encode() + _to_bytes(payload)
    # Confere todas as combinações em vez de parar na primeira, para o tempo não depender de qual
    # segredo (ou qual ``v1``) bateu.
    matched = False
    for s in secrets:
        expected = hmac.new(s.encode("utf-8"), signed, hashlib.sha256).digest()
        for candidate in signatures:
            if hmac.compare_digest(expected, candidate):
                matched = True
    return None if matched else "signature_mismatch"


def _parse_signature_header(header: str) -> Optional[tuple[int, list[bytes]]]:
    """Lê ``t=<unix>,v1=<hex>[,v1=<hex>...]``. Esquemas desconhecidos (``v2=``) são ignorados."""
    timestamp: Optional[int] = None
    signatures: list[bytes] = []
    for part in header.split(","):
        key, sep, value = part.partition("=")
        if not sep:
            continue
        key, value = key.strip(), value.strip()
        if key == "t" and _DIGITS.match(value):
            timestamp = int(value)
        elif key == "v1" and _HEX64.match(value):
            signatures.append(bytes.fromhex(value))
    if timestamp is None or not signatures:
        return None
    return timestamp, signatures


def _to_bytes(payload: Any) -> bytes:
    if isinstance(payload, str):
        return payload.encode("utf-8")
    return bytes(payload)
