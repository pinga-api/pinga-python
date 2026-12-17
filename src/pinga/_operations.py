"""Registro das operações do contrato que o SDK cobre, pelo ``operationId`` do openapi-public.json.

Todo método de recurso chama ``_request("<operationId>", ...)`` ou ``_paginate("<operationId>", ...)``
com uma chave daqui. O gate de cobertura (scripts/check_coverage.py) confere método, path e
``Idempotency-Key`` de cada entrada contra o contrato, e confere que cada entrada é usada.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

HttpMethod = Literal["GET", "POST", "PUT", "PATCH", "DELETE"]


@dataclass(frozen=True)
class OperationSpec:
    method: HttpMethod
    #: Path do contrato, com ``{param}`` no lugar dos parâmetros.
    path: str
    #: A operação aceita ``Idempotency-Key``. O SDK manda a chave (a do chamador, ou uma gerada) e,
    #: por isso, pode retentar a escrita com segurança.
    idempotent: bool


def _op(method: HttpMethod, path: str, idempotent: bool = False) -> OperationSpec:
    return OperationSpec(method, path, idempotent)


OPERATIONS: dict[str, OperationSpec] = {
    # Envio
    "sendEmail": _op("POST", "/v1/emails", True),
    "validateEmail": _op("POST", "/v1/emails/validate"),
    # Tipos de notificação
    "createNotificationType": _op("POST", "/v1/notifications", True),
    "listNotificationTypes": _op("GET", "/v1/notifications"),
    "getNotificationType": _op("GET", "/v1/notifications/{slug}"),
    "updateNotificationType": _op("PUT", "/v1/notifications/{slug}", True),
    "deleteNotificationType": _op("DELETE", "/v1/notifications/{slug}"),
    "triggerNotification": _op("POST", "/v1/notifications/{slug}/trigger", True),
    # Templates
    "createTemplate": _op("POST", "/v1/templates", True),
    "listTemplates": _op("GET", "/v1/templates"),
    "getTemplate": _op("GET", "/v1/templates/{id}"),
    "updateTemplate": _op("PUT", "/v1/templates/{id}", True),
    "deleteTemplate": _op("DELETE", "/v1/templates/{id}"),
    "getTemplateBySlug": _op("GET", "/v1/templates/by-slug/{slug}"),
    "listTemplateVersions": _op("GET", "/v1/templates/{id}/versions"),
    "publishTemplate": _op("POST", "/v1/templates/{id}/publish", True),
    "discardTemplateDraft": _op("DELETE", "/v1/templates/{id}/draft"),
    "archiveTemplate": _op("POST", "/v1/templates/{id}/archive"),
    "unarchiveTemplate": _op("POST", "/v1/templates/{id}/unarchive"),
    "getTemplateDeletionPreflight": _op("GET", "/v1/templates/{id}/deletion-preflight"),
    "previewTemplate": _op("POST", "/v1/templates/{id}/preview"),
    "diffTemplateVersion": _op("GET", "/v1/templates/{id}/versions/{n}/diff"),
    "restoreTemplateVersion": _op("POST", "/v1/templates/{id}/versions/{n}/restore", True),
    "exportTemplate": _op("GET", "/v1/templates/{id}/export"),
    "exportTemplateVersion": _op("GET", "/v1/templates/{id}/versions/{n}/export"),
    "importTemplate": _op("POST", "/v1/templates/import", True),
    # Entregas
    "listDeliveries": _op("GET", "/v1/deliveries"),
    "getDelivery": _op("GET", "/v1/deliveries/{id}"),
    "resendDelivery": _op("POST", "/v1/deliveries/{id}/resend", True),
    "listDeliveryWebhookAttempts": _op("GET", "/v1/deliveries/{id}/webhook-attempts"),
    # Webhooks
    "createWebhook": _op("POST", "/v1/webhooks"),
    "listWebhooks": _op("GET", "/v1/webhooks"),
    "getWebhook": _op("GET", "/v1/webhooks/{id}"),
    "updateWebhook": _op("PUT", "/v1/webhooks/{id}"),
    "deleteWebhook": _op("DELETE", "/v1/webhooks/{id}"),
    "rotateWebhookSecret": _op("POST", "/v1/webhooks/{id}/rotate-secret"),
    "testWebhook": _op("POST", "/v1/webhooks/{id}/test"),
    "listWebhookAttempts": _op("GET", "/v1/webhooks/{id}/attempts"),
    "reactivateWebhook": _op("POST", "/v1/webhooks/{id}/reactivate"),
    "replayFailedWebhookAttempts": _op("POST", "/v1/webhooks/{id}/replay-failed"),
    # Supressões
    "createSuppression": _op("POST", "/v1/suppressions"),
    "listSuppressions": _op("GET", "/v1/suppressions"),
    "deleteSuppression": _op("DELETE", "/v1/suppressions/{email}"),
}
