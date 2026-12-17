"""Recursos do cliente assíncrono.

Gerado por scripts/generate_async.py a partir de _sync.py. Não edite à mão.
"""


from __future__ import annotations

from typing import TYPE_CHECKING, Any, Mapping, Optional

from .._core import RequestOptions
from .._pagination import AsyncPager
from ..types import (
    ArchiveTemplateParams,
    CreateNotificationTypeParams,
    CreateNotificationTypeResponse,
    CreateSuppressionParams,
    CreateTemplateParams,
    CreateWebhookParams,
    DeleteTemplateParams,
    Delivery,
    DeliveryListItem,
    DiffTemplateVersionParams,
    DiffTemplateVersionResponse,
    EmailValidation,
    ExportTemplateParams,
    GetTemplateParams,
    ImportTemplateParams,
    ImportTemplateResponse,
    ListDeliveriesParams,
    ListDeliveryWebhookAttemptsParams,
    ListNotificationTypesParams,
    ListSuppressionsParams,
    ListTemplatesParams,
    ListTemplateVersionsParams,
    ListWebhookAttemptsParams,
    ListWebhooksParams,
    NotificationType,
    NotificationTypeListItem,
    PreviewTemplateParams,
    PreviewTemplateResponse,
    PublishTemplateParams,
    ReplayFailedWebhookAttemptsParams,
    ReplayFailedWebhookAttemptsResponse,
    ResendDeliveryParams,
    ResendDeliveryResponse,
    RestoreTemplateVersionParams,
    RestoreTemplateVersionResponse,
    SendEmailParams,
    SendEmailResponse,
    Suppression,
    Template,
    TemplateDeletionPreflight,
    TemplateExport,
    TemplateListItem,
    TemplateVersion,
    TestWebhookResponse,
    TriggerNotificationParams,
    TriggerNotificationResponse,
    UpdateNotificationTypeParams,
    UpdateNotificationTypeResponse,
    UpdateTemplateParams,
    UpdateWebhookParams,
    Webhook,
    WebhookAttempt,
    WebhookDetail,
    WebhookEvent,
    WebhookWithSecret,
)
from ..webhooks import Payload, Secret, construct_webhook_event, verify_webhook_signature

if TYPE_CHECKING:
    from .._core import AsyncHttpClient

Headers = Optional[Mapping[str, str]]


def _opts(
    idempotency_key: Optional[str] = None,
    max_retries: Optional[int] = None,
    timeout: Optional[float] = None,
    extra_headers: Headers = None,
) -> RequestOptions:
    return RequestOptions(idempotency_key, max_retries, timeout, extra_headers)


def _q(params: Optional[Mapping[str, Any]]) -> dict[str, Any]:
    return dict(params or {})


class _Resource:
    def __init__(self, http: "AsyncHttpClient") -> None:
        self._http = http


class Emails(_Resource):
    async def send(
        self,
        params: SendEmailParams,
        *,
        test: Optional[bool] = None,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> SendEmailResponse:
        """Enfileira um envio: HTML direto (``html``/``text`` + ``subject``) ou por template.

        Responde 202 com o ``delivery_id``; acompanhe a entrega por ``deliveries.get``. ``test=True``
        renderiza o rascunho do template em vez da versão publicada.
        """
        return await self._http._request(  # type: ignore[no-any-return]
            "sendEmail",
            query={"test": test},
            body=params,
            options=_opts(idempotency_key, max_retries, timeout, extra_headers),
        )

    async def validate(
        self,
        email: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> EmailValidation:
        """Diz se um endereço pode receber email, com as mesmas regras que o envio aplica.

        Feito para o cadastro: valide antes de gravar o endereço. Não envia nada e não grava nada.
        Endereço recusável é um retorno normal (``result`` ``"undeliverable"``), não exceção; só
        requisição malformada (``email`` vazio) vira ``PingaError`` com status ``422``.

        ``result`` é ``"deliverable"``, ``"undeliverable"`` ou ``"unknown"``, e ``reason`` é
        ``"invalid_syntax"``, ``"likely_typo"``, ``"undeliverable_domain"`` ou ``None``. Trate valor
        desconhecido com tolerância: a API pode acrescentar outros. ``suggestion`` traz o endereço
        corrigido quando há erro de digitação provável (``ana@gmial.com`` → ``ana@gmail.com``).
        """
        return await self._http._request(  # type: ignore[no-any-return]
            "validateEmail", body={"email": email}, options=_opts(None, max_retries, timeout, extra_headers)
        )


class Notifications(_Resource):
    """Tipos de notificação: um evento do seu produto ligado a um template."""

    async def create(
        self,
        params: CreateNotificationTypeParams,
        *,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> CreateNotificationTypeResponse:
        return await self._http._request(  # type: ignore[no-any-return]
            "createNotificationType", body=params, options=_opts(idempotency_key, max_retries, timeout, extra_headers)
        )

    def list(
        self,
        params: Optional[ListNotificationTypesParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> AsyncPager[NotificationTypeListItem]:
        return self._http._paginate(
            "listNotificationTypes", query=_q(params), options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def get(
        self,
        slug: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> NotificationType:
        return await self._http._request(  # type: ignore[no-any-return]
            "getNotificationType", path={"slug": slug}, options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def update(
        self,
        slug: str,
        params: UpdateNotificationTypeParams,
        *,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> UpdateNotificationTypeResponse:
        return await self._http._request(  # type: ignore[no-any-return]
            "updateNotificationType",
            path={"slug": slug},
            body=params,
            options=_opts(idempotency_key, max_retries, timeout, extra_headers),
        )

    async def delete(
        self,
        slug: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> None:
        await self._http._request(
            "deleteNotificationType", path={"slug": slug}, options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def trigger(
        self,
        slug: str,
        params: TriggerNotificationParams,
        *,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> TriggerNotificationResponse:
        """Dispara o tipo de notificação para um destinatário. Responde 202 com o ``delivery_id``."""
        return await self._http._request(  # type: ignore[no-any-return]
            "triggerNotification",
            path={"slug": slug},
            body=params,
            options=_opts(idempotency_key, max_retries, timeout, extra_headers),
        )


class Templates(_Resource):
    """Templates. Criar já publica a versão 1; ``update`` grava um rascunho e ``publish`` o promove
    à próxima versão. Versões publicadas são imutáveis."""

    async def create(
        self,
        params: CreateTemplateParams,
        *,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Template:
        return await self._http._request(  # type: ignore[no-any-return]
            "createTemplate", body=params, options=_opts(idempotency_key, max_retries, timeout, extra_headers)
        )

    def list(
        self,
        params: Optional[ListTemplatesParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> AsyncPager[TemplateListItem]:
        return self._http._paginate("listTemplates", query=_q(params), options=_opts(None, max_retries, timeout, extra_headers))

    async def get(
        self,
        id: str,
        params: Optional[GetTemplateParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Template:
        return await self._http._request(  # type: ignore[no-any-return]
            "getTemplate", path={"id": id}, query=_q(params), options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def get_by_slug(
        self,
        slug: str,
        params: Optional[GetTemplateParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Template:
        return await self._http._request(  # type: ignore[no-any-return]
            "getTemplateBySlug",
            path={"slug": slug},
            query=_q(params),
            options=_opts(None, max_retries, timeout, extra_headers),
        )

    async def update(
        self,
        id: str,
        params: UpdateTemplateParams,
        *,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Template:
        """Grava um rascunho. Para valer nos envios, publique com ``publish``."""
        return await self._http._request(  # type: ignore[no-any-return]
            "updateTemplate", path={"id": id}, body=params, options=_opts(idempotency_key, max_retries, timeout, extra_headers)
        )

    async def delete(
        self,
        id: str,
        params: Optional[DeleteTemplateParams] = None,
        *,
        force: Optional[bool] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> None:
        """Apaga o template. ``force=True`` dispensa arquivar antes (ver ``deletion_preflight``)."""
        await self._http._request(
            "deleteTemplate",
            path={"id": id},
            query={"force": force},
            body=params,
            options=_opts(None, max_retries, timeout, extra_headers),
        )

    async def deletion_preflight(
        self,
        id: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> TemplateDeletionPreflight:
        """O que impede a exclusão agora, antes de tentar."""
        return await self._http._request(  # type: ignore[no-any-return]
            "getTemplateDeletionPreflight", path={"id": id}, options=_opts(None, max_retries, timeout, extra_headers)
        )

    def list_versions(
        self,
        id: str,
        params: Optional[ListTemplateVersionsParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> AsyncPager[TemplateVersion]:
        return self._http._paginate(
            "listTemplateVersions",
            path={"id": id},
            query=_q(params),
            options=_opts(None, max_retries, timeout, extra_headers),
        )

    async def publish(
        self,
        id: str,
        params: Optional[PublishTemplateParams] = None,
        *,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Template:
        """Promove o rascunho à próxima versão publicada."""
        return await self._http._request(  # type: ignore[no-any-return]
            "publishTemplate", path={"id": id}, body=params, options=_opts(idempotency_key, max_retries, timeout, extra_headers)
        )

    async def discard_draft(
        self,
        id: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> None:
        await self._http._request("discardTemplateDraft", path={"id": id}, options=_opts(None, max_retries, timeout, extra_headers))

    async def archive(
        self,
        id: str,
        params: Optional[ArchiveTemplateParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Template:
        return await self._http._request(  # type: ignore[no-any-return]
            "archiveTemplate", path={"id": id}, body=params, options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def unarchive(
        self,
        id: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Template:
        return await self._http._request(  # type: ignore[no-any-return]
            "unarchiveTemplate", path={"id": id}, options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def preview(
        self,
        id: str,
        params: Optional[PreviewTemplateParams] = None,
        *,
        version: Optional[int] = None,
        use_draft: Optional[bool] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> PreviewTemplateResponse:
        """Renderiza o template. ``version`` escolhe a versão publicada; ``use_draft`` usa o rascunho."""
        return await self._http._request(  # type: ignore[no-any-return]
            "previewTemplate",
            path={"id": id},
            query={"version": version, "use_draft": use_draft},
            body=params if params is not None else {},
            options=_opts(None, max_retries, timeout, extra_headers),
        )

    async def diff_version(
        self,
        id: str,
        version: int,
        params: Optional[DiffTemplateVersionParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> DiffTemplateVersionResponse:
        return await self._http._request(  # type: ignore[no-any-return]
            "diffTemplateVersion",
            path={"id": id, "n": version},
            query=_q(params),
            options=_opts(None, max_retries, timeout, extra_headers),
        )

    async def restore_version(
        self,
        id: str,
        version: int,
        params: Optional[RestoreTemplateVersionParams] = None,
        *,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> RestoreTemplateVersionResponse:
        """Publica uma cópia de uma versão antiga como a próxima versão."""
        return await self._http._request(  # type: ignore[no-any-return]
            "restoreTemplateVersion",
            path={"id": id, "n": version},
            body=params,
            options=_opts(idempotency_key, max_retries, timeout, extra_headers),
        )

    async def export(
        self,
        id: str,
        params: Optional[ExportTemplateParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> TemplateExport:
        """Exporta a versão ativa num envelope que ``import_`` aceita de volta."""
        return await self._http._request(  # type: ignore[no-any-return]
            "exportTemplate", path={"id": id}, query=_q(params), options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def export_version(
        self,
        id: str,
        version: int,
        params: Optional[ExportTemplateParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> TemplateExport:
        return await self._http._request(  # type: ignore[no-any-return]
            "exportTemplateVersion",
            path={"id": id, "n": version},
            query=_q(params),
            options=_opts(None, max_retries, timeout, extra_headers),
        )

    async def import_(
        self,
        envelope: ImportTemplateParams,
        *,
        slug: Optional[str] = None,
        name: Optional[str] = None,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> ImportTemplateResponse:
        """Importa um envelope de ``export``. ``slug`` e ``name`` importam sob outro slug ou nome."""
        return await self._http._request(  # type: ignore[no-any-return]
            "importTemplate",
            query={"slug": slug, "name": name},
            body=envelope,
            options=_opts(idempotency_key, max_retries, timeout, extra_headers),
        )


class Deliveries(_Resource):
    """Entregas: cada envio aceito, com status e linha do tempo de eventos."""

    def list(
        self,
        params: Optional[ListDeliveriesParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> AsyncPager[DeliveryListItem]:
        return self._http._paginate("listDeliveries", query=_q(params), options=_opts(None, max_retries, timeout, extra_headers))

    async def get(
        self,
        id: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Delivery:
        return await self._http._request(  # type: ignore[no-any-return]
            "getDelivery", path={"id": id}, options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def resend(
        self,
        id: str,
        params: Optional[ResendDeliveryParams] = None,
        *,
        idempotency_key: Optional[str] = None,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> ResendDeliveryResponse:
        """Reenvia a entrega como uma nova, opcionalmente para outro destinatário."""
        return await self._http._request(  # type: ignore[no-any-return]
            "resendDelivery", path={"id": id}, body=params, options=_opts(idempotency_key, max_retries, timeout, extra_headers)
        )

    def list_webhook_attempts(
        self,
        id: str,
        params: Optional[ListDeliveryWebhookAttemptsParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> AsyncPager[WebhookAttempt]:
        return self._http._paginate(
            "listDeliveryWebhookAttempts",
            path={"id": id},
            query=_q(params),
            options=_opts(None, max_retries, timeout, extra_headers),
        )


class Webhooks(_Resource):
    """Webhooks de saída: a Pinga chama o seu endpoint a cada evento de entrega."""

    async def create(
        self,
        params: CreateWebhookParams,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> WebhookWithSecret:
        """Cria o webhook. O ``secret`` vem em texto puro só nesta resposta: guarde-o."""
        return await self._http._request(  # type: ignore[no-any-return]
            "createWebhook", body=params, options=_opts(None, max_retries, timeout, extra_headers)
        )

    def list(
        self,
        params: Optional[ListWebhooksParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> AsyncPager[Webhook]:
        return self._http._paginate("listWebhooks", query=_q(params), options=_opts(None, max_retries, timeout, extra_headers))

    async def get(
        self,
        id: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> WebhookDetail:
        return await self._http._request(  # type: ignore[no-any-return]
            "getWebhook", path={"id": id}, options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def update(
        self,
        id: str,
        params: UpdateWebhookParams,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Webhook:
        return await self._http._request(  # type: ignore[no-any-return]
            "updateWebhook", path={"id": id}, body=params, options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def delete(
        self,
        id: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> None:
        await self._http._request("deleteWebhook", path={"id": id}, options=_opts(None, max_retries, timeout, extra_headers))

    async def rotate_secret(
        self,
        id: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> WebhookWithSecret:
        """Gera um segredo novo, que passa a valer na próxima entrega, sem janela de graça.

        Aceite os dois segredos por alguns minutos: ``verify_signature(secret=[novo, antigo], ...)``.
        """
        return await self._http._request(  # type: ignore[no-any-return]
            "rotateWebhookSecret", path={"id": id}, options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def test(
        self,
        id: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> TestWebhookResponse:
        """Dispara um evento ``test``, assinado como os reais."""
        return await self._http._request(  # type: ignore[no-any-return]
            "testWebhook", path={"id": id}, options=_opts(None, max_retries, timeout, extra_headers)
        )

    def list_attempts(
        self,
        id: str,
        params: Optional[ListWebhookAttemptsParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> AsyncPager[WebhookAttempt]:
        return self._http._paginate(
            "listWebhookAttempts",
            path={"id": id},
            query=_q(params),
            options=_opts(None, max_retries, timeout, extra_headers),
        )

    async def reactivate(
        self,
        id: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Webhook:
        """Reativa um webhook desativado por falhas seguidas."""
        return await self._http._request(  # type: ignore[no-any-return]
            "reactivateWebhook", path={"id": id}, options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def replay_failed(
        self,
        id: str,
        params: Optional[ReplayFailedWebhookAttemptsParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> ReplayFailedWebhookAttemptsResponse:
        """Reenfileira as tentativas que esgotaram as retentativas."""
        return await self._http._request(  # type: ignore[no-any-return]
            "replayFailedWebhookAttempts",
            path={"id": id},
            query=_q(params),
            options=_opts(None, max_retries, timeout, extra_headers),
        )

    @staticmethod
    def verify_signature(
        *,
        payload: Payload,
        signature: Optional[str],
        secret: Secret,
        tolerance_seconds: Optional[float] = None,
    ) -> bool:
        """Atalho para ``pinga.verify_webhook_signature``. Não faz chamada à API."""
        return verify_webhook_signature(payload=payload, signature=signature, secret=secret, tolerance_seconds=tolerance_seconds)

    @staticmethod
    def construct_event(
        *,
        payload: Payload,
        signature: Optional[str],
        secret: Secret,
        tolerance_seconds: Optional[float] = None,
    ) -> WebhookEvent:
        """Atalho para ``pinga.construct_webhook_event``. Não faz chamada à API."""
        return construct_webhook_event(payload=payload, signature=signature, secret=secret, tolerance_seconds=tolerance_seconds)


class Suppressions(_Resource):
    """Supressões: endereços que não recebem mais nada (bounce, reclamação ou bloqueio manual)."""

    async def create(
        self,
        params: CreateSuppressionParams,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> Suppression:
        """Suprime um endereço. Responde 200 se ele já estava suprimido."""
        return await self._http._request(  # type: ignore[no-any-return]
            "createSuppression", body=params, options=_opts(None, max_retries, timeout, extra_headers)
        )

    def list(
        self,
        params: Optional[ListSuppressionsParams] = None,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> AsyncPager[Suppression]:
        return self._http._paginate(
            "listSuppressions", query=_q(params), options=_opts(None, max_retries, timeout, extra_headers)
        )

    async def delete(
        self,
        email: str,
        *,
        max_retries: Optional[int] = None,
        timeout: Optional[float] = None,
        extra_headers: Headers = None,
    ) -> None:
        await self._http._request("deleteSuppression", path={"email": email}, options=_opts(None, max_retries, timeout, extra_headers))
