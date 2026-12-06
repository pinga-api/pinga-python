"""SDK oficial em Python da Pinga, API de email transacional."""

from . import types
from ._client import AsyncPinga, Pinga
from ._core import DEFAULT_BASE_URL, RequestOptions
from ._errors import PingaError, SdkErrorType
from ._pagination import AsyncPage, AsyncPager, SyncPage
from ._version import VERSION
from .webhooks import (
    DEFAULT_WEBHOOK_TOLERANCE_SECONDS,
    PingaWebhookVerificationError,
    WebhookVerificationFailure,
    construct_webhook_event,
    verify_webhook_signature,
)

__version__ = VERSION

__all__ = [
    "DEFAULT_BASE_URL",
    "DEFAULT_WEBHOOK_TOLERANCE_SECONDS",
    "VERSION",
    "AsyncPage",
    "AsyncPager",
    "AsyncPinga",
    "Pinga",
    "PingaError",
    "PingaWebhookVerificationError",
    "RequestOptions",
    "SdkErrorType",
    "SyncPage",
    "WebhookVerificationFailure",
    "__version__",
    "construct_webhook_event",
    "types",
    "verify_webhook_signature",
]
