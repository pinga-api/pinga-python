"""Cada método de recurso chama a operação certa do registro, com método, path e idempotência
iguais aos declarados — nos dois clientes."""

from __future__ import annotations

from typing import Any, Callable

import pytest

from pinga._operations import OPERATIONS

from .conftest import json_response, mock

PAGE = {"data": [], "has_more": False}

# (operationId, chamada, path esperado)
CASES: list[tuple[str, Callable[[Any], Any], str]] = [
    ("sendEmail", lambda p: p.emails.send({"subject": "x"}), "/v1/emails"),
    ("validateEmail", lambda p: p.emails.validate("ana@exemplo.com.br"), "/v1/emails/validate"),
    ("createNotificationType", lambda p: p.notifications.create({"slug": "s", "name": "n"}), "/v1/notifications"),
    ("listNotificationTypes", lambda p: p.notifications.list(), "/v1/notifications"),
    ("getNotificationType", lambda p: p.notifications.get("s"), "/v1/notifications/s"),
    ("updateNotificationType", lambda p: p.notifications.update("s", {"name": "n"}), "/v1/notifications/s"),
    ("deleteNotificationType", lambda p: p.notifications.delete("s"), "/v1/notifications/s"),
    (
        "triggerNotification",
        lambda p: p.notifications.trigger("s", {"recipient": {"email": "a@b.c"}}),
        "/v1/notifications/s/trigger",
    ),
    ("createTemplate", lambda p: p.templates.create({"slug": "s", "name": "n"}), "/v1/templates"),
    ("listTemplates", lambda p: p.templates.list({"search": "x"}), "/v1/templates"),
    ("getTemplate", lambda p: p.templates.get("t1", {"version": 2}), "/v1/templates/t1"),
    ("getTemplateBySlug", lambda p: p.templates.get_by_slug("boas"), "/v1/templates/by-slug/boas"),
    ("updateTemplate", lambda p: p.templates.update("t1", {"subject": "x"}), "/v1/templates/t1"),
    ("deleteTemplate", lambda p: p.templates.delete("t1", force=True), "/v1/templates/t1"),
    ("getTemplateDeletionPreflight", lambda p: p.templates.deletion_preflight("t1"), "/v1/templates/t1/deletion-preflight"),
    ("listTemplateVersions", lambda p: p.templates.list_versions("t1"), "/v1/templates/t1/versions"),
    ("publishTemplate", lambda p: p.templates.publish("t1", {"change_summary": "x"}), "/v1/templates/t1/publish"),
    ("discardTemplateDraft", lambda p: p.templates.discard_draft("t1"), "/v1/templates/t1/draft"),
    ("archiveTemplate", lambda p: p.templates.archive("t1"), "/v1/templates/t1/archive"),
    ("unarchiveTemplate", lambda p: p.templates.unarchive("t1"), "/v1/templates/t1/unarchive"),
    ("previewTemplate", lambda p: p.templates.preview("t1", use_draft=True), "/v1/templates/t1/preview"),
    ("diffTemplateVersion", lambda p: p.templates.diff_version("t1", 2, {"against": 1}), "/v1/templates/t1/versions/2/diff"),
    ("restoreTemplateVersion", lambda p: p.templates.restore_version("t1", 1), "/v1/templates/t1/versions/1/restore"),
    ("exportTemplate", lambda p: p.templates.export("t1", {"as": "json"}), "/v1/templates/t1/export"),
    ("exportTemplateVersion", lambda p: p.templates.export_version("t1", 3), "/v1/templates/t1/versions/3/export"),
    ("importTemplate", lambda p: p.templates.import_({"format": "x"}, slug="novo"), "/v1/templates/import"),
    ("listDeliveries", lambda p: p.deliveries.list({"status": "bounced"}), "/v1/deliveries"),
    ("getDelivery", lambda p: p.deliveries.get("d1"), "/v1/deliveries/d1"),
    ("resendDelivery", lambda p: p.deliveries.resend("d1"), "/v1/deliveries/d1/resend"),
    ("listDeliveryWebhookAttempts", lambda p: p.deliveries.list_webhook_attempts("d1"), "/v1/deliveries/d1/webhook-attempts"),
    ("createWebhook", lambda p: p.webhooks.create({"url": "https://x", "events": []}), "/v1/webhooks"),
    ("listWebhooks", lambda p: p.webhooks.list(), "/v1/webhooks"),
    ("getWebhook", lambda p: p.webhooks.get("w1"), "/v1/webhooks/w1"),
    ("updateWebhook", lambda p: p.webhooks.update("w1", {"url": "https://y"}), "/v1/webhooks/w1"),
    ("deleteWebhook", lambda p: p.webhooks.delete("w1"), "/v1/webhooks/w1"),
    ("rotateWebhookSecret", lambda p: p.webhooks.rotate_secret("w1"), "/v1/webhooks/w1/rotate-secret"),
    ("testWebhook", lambda p: p.webhooks.test("w1"), "/v1/webhooks/w1/test"),
    ("listWebhookAttempts", lambda p: p.webhooks.list_attempts("w1"), "/v1/webhooks/w1/attempts"),
    ("reactivateWebhook", lambda p: p.webhooks.reactivate("w1"), "/v1/webhooks/w1/reactivate"),
    ("replayFailedWebhookAttempts", lambda p: p.webhooks.replay_failed("w1", {"max": 10}), "/v1/webhooks/w1/replay-failed"),
    ("createSuppression", lambda p: p.suppressions.create({"email": "a@b.c", "reason": "manual"}), "/v1/suppressions"),
    ("listSuppressions", lambda p: p.suppressions.list(), "/v1/suppressions"),
    ("deleteSuppression", lambda p: p.suppressions.delete("a@b.c"), "/v1/suppressions/a%40b.c"),
]


def test_casos_cobrem_o_registro_inteiro() -> None:
    assert sorted(op for op, _, _ in CASES) == sorted(OPERATIONS)
    assert len(OPERATIONS) == 43


def _check(op: str, request: Any, path: str) -> None:
    spec = OPERATIONS[op]
    assert request.method == spec.method
    assert request.url.raw_path.split(b"?")[0].decode() == path
    assert ("idempotency-key" in request.headers) == spec.idempotent


@pytest.mark.parametrize(("op", "call", "path"), CASES, ids=[c[0] for c in CASES])
def test_sync(op: str, call: Callable[[Any], Any], path: str) -> None:
    m = mock(json_response(200, PAGE))
    result = call(m.sync_client())
    if hasattr(result, "data"):
        list(result)
    _check(op, m.requests[0], path)


@pytest.mark.parametrize(("op", "call", "path"), CASES, ids=[c[0] for c in CASES])
async def test_async(op: str, call: Callable[[Any], Any], path: str) -> None:
    m = mock(json_response(200, PAGE))
    await call(m.async_client())
    _check(op, m.requests[0], path)


def test_query_especificas() -> None:
    m = mock(json_response(200, {}))
    client = m.sync_client()
    client.templates.delete("t1", force=True)
    client.templates.preview("t1", version=3)
    client.templates.import_({}, slug="novo", name="Novo")
    assert m.requests[0].url.params["force"] == "true"
    assert m.requests[1].url.params["version"] == "3"
    assert m.requests[1].content == b"{}"
    assert dict(m.requests[2].url.params) == {"slug": "novo", "name": "Novo"}
