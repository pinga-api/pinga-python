"""Apelidos legíveis sobre os tipos gerados do contrato (``pinga._generated``).

Todos são ``TypedDict`` com ``total=False``: parâmetros são dicionários comuns e respostas são o JSON
da API como ``dict``. Campo desconhecido na resposta é preservado e nunca vira erro.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Optional, TypedDict, Union

from . import _generated as g

# Problem Details
ProblemDetails = g.ProblemDetails

# Envio
SendEmailParams = g.SendEmailRequest
SendEmailResponse = g.SendEmailResponse
#: Resultado de ``emails.validate``. ``result``: ``"deliverable"``, ``"undeliverable"`` ou ``"unknown"``;
#: ``reason``: ``"invalid_syntax"``, ``"likely_typo"``, ``"undeliverable_domain"`` ou ``None``. Os dois
#: são ``str``: a API pode acrescentar valores, e valor novo nunca é erro.
EmailValidation = g.ValidateEmailResponse

# Tipos de notificação
CreateNotificationTypeParams = g.CreateNotificationTypeRequest
CreateNotificationTypeResponse = g.CreateNotificationTypeResponse
UpdateNotificationTypeParams = g.UpdateNotificationTypeRequest
UpdateNotificationTypeResponse = g.UpdateNotificationTypeResponse
NotificationType = g.GetNotificationTypeBySlugResponse
NotificationTypeListItem = g.NotificationTypeListItem
TriggerNotificationParams = g.TriggerNotificationRequest
TriggerNotificationResponse = g.TriggerNotificationResponse

# Templates
CreateTemplateParams = g.CreateTemplateRequest
UpdateTemplateParams = g.UpdateTemplateRequest
Template = g.TemplateResponse
TemplateListItem = g.TemplateListItem
TemplateVersion = g.TemplateVersionResponse
DeleteTemplateParams = g.DeleteTemplateRequest
PublishTemplateParams = g.PublishTemplateRequest
ArchiveTemplateParams = g.ArchiveTemplateRequest
TemplateDeletionPreflight = g.DeletionPreflightResponse
PreviewTemplateParams = g.PreviewTemplateRequest
PreviewTemplateResponse = g.PreviewTemplateResponse
DiffTemplateVersionResponse = g.DiffTemplateVersionResponse
RestoreTemplateVersionParams = g.RestoreTemplateVersionRequest
RestoreTemplateVersionResponse = g.RestoreTemplateVersionResponse
TemplateExport = g.TemplateExportEnvelope
ImportTemplateParams = g.ImportTemplateRequest
ImportTemplateResponse = g.ImportTemplateResponse

# Entregas
Delivery = g.DeliveryDetailResponse
DeliveryListItem = g.DeliveryListItem
ResendDeliveryParams = g.ResendDeliveryRequest
ResendDeliveryResponse = g.ResendDeliveryResponse

# Webhooks
CreateWebhookParams = g.CreateCustomerWebhookRequest
#: Resposta da criação e da rotação: a única vez em que o ``secret`` vem em texto puro.
WebhookWithSecret = g.CreateCustomerWebhookResponse
UpdateWebhookParams = g.UpdateCustomerWebhookRequest
Webhook = g.CustomerWebhookResponse
WebhookDetail = g.GetCustomerWebhookResponse
TestWebhookResponse = g.TestWebhookResponse
WebhookAttempt = g.WebhookAttemptResponse
ReplayFailedWebhookAttemptsResponse = g.ReplayFailedResponse

# Supressões
CreateSuppressionParams = g.CreateSuppressionRequest
Suppression = g.SuppressionResponse

DateLike = Union[str, datetime]


# Parâmetros de query das listagens. Valores ``None`` são omitidos.
class ListNotificationTypesParams(TypedDict, total=False):
    cursor: Optional[str]
    limit: Optional[int]


class ListTemplatesParams(TypedDict, total=False):
    cursor: Optional[str]
    limit: Optional[int]
    search: Optional[str]
    is_active: Optional[bool]
    archived: Optional[bool]
    include_archived: Optional[bool]


class GetTemplateParams(TypedDict, total=False):
    version: Optional[int]
    include_versions: Optional[bool]


class ListTemplateVersionsParams(TypedDict, total=False):
    cursor: Optional[str]
    limit: Optional[int]


class DiffTemplateVersionParams(TypedDict, total=False):
    against: Optional[int]


ExportTemplateParams = TypedDict("ExportTemplateParams", {"as": Optional[str]}, total=False)


class ListDeliveriesParams(TypedDict, total=False):
    status: Optional[str]
    mode: Optional[str]
    channel: Optional[str]
    template_id: Optional[str]
    notification_type_slug: Optional[str]
    recipient_email: Optional[str]
    recipient_email_contains: Optional[str]
    q: Optional[str]
    created_after: Optional[DateLike]
    created_before: Optional[DateLike]
    cursor: Optional[str]
    limit: Optional[int]


class ListDeliveryWebhookAttemptsParams(TypedDict, total=False):
    event_id: Optional[str]
    event_type: Optional[str]
    status: Optional[str]
    cursor: Optional[str]
    limit: Optional[int]


class ListWebhooksParams(TypedDict, total=False):
    status: Optional[str]
    cursor: Optional[str]
    limit: Optional[int]


class ListWebhookAttemptsParams(TypedDict, total=False):
    event_id: Optional[str]
    status: Optional[str]
    cursor: Optional[str]
    limit: Optional[int]


class ReplayFailedWebhookAttemptsParams(TypedDict, total=False):
    since: Optional[DateLike]
    until: Optional[DateLike]
    max: Optional[int]


class ListSuppressionsParams(TypedDict, total=False):
    reason: Optional[str]
    source: Optional[str]
    search: Optional[str]
    cursor: Optional[str]
    limit: Optional[int]


# Eventos de webhook. Campos novos podem aparecer a qualquer momento.
class WebhookDelivery(TypedDict, total=False):
    id: str
    status: str
    channel: str
    from_address: Optional[str]
    from_name: Optional[str]
    subject: Optional[str]
    recipient: Optional[dict[str, Any]]
    template: Optional[dict[str, Any]]
    notification_type: Optional[dict[str, Any]]
    failure_reason: Optional[str]
    metadata: dict[str, str]
    created_at: str
    sent_at: Optional[str]


class WebhookEventData(TypedDict, total=False):
    delivery: Optional[WebhookDelivery]
    event: Optional[dict[str, Any]]


class WebhookEvent(TypedDict, total=False):
    """Envelope comum a todo evento de webhook."""

    id: str
    #: Ex.: ``email.delivered``, ``email.bounced``, ``test``. Trate tipo desconhecido com tolerância.
    type: str
    created_at: str
    api_version: str
    data: WebhookEventData
