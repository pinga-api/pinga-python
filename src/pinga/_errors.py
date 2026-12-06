from __future__ import annotations

import json
from typing import Any, Mapping, Optional


class SdkErrorType:
    """``type`` dos erros que nascem no próprio SDK, sem resposta HTTP (``status`` é ``0``).

    Os erros que a API devolve trazem o ``type`` do Problem Details, uma URI como
    ``https://pinga.api.br/errors/validation``.
    """

    #: Falha de rede: DNS, conexão recusada, TLS.
    CONNECTION = "connection_error"
    #: A requisição passou do ``timeout``.
    TIMEOUT = "timeout"
    #: Resposta 2xx com corpo que não é JSON válido.
    INVALID_RESPONSE = "invalid_response"


class PingaError(Exception):
    """Erro de toda chamada do SDK.

    Para lógica de programa, use ``type``: é a URI estável do Problem Details (RFC 9457) e não muda
    entre versões. ``title`` e ``detail`` são texto para humanos.
    """

    def __init__(
        self,
        *,
        status: int,
        type: str,
        title: Optional[str] = None,
        detail: Optional[str] = None,
        instance: Optional[str] = None,
        trace_id: Optional[str] = None,
        code: Optional[str] = None,
        errors: Any = None,
        variable_errors: Optional[list[dict[str, Any]]] = None,
        headers: Optional[Mapping[str, str]] = None,
        body: Any = None,
    ) -> None:
        #: Status HTTP. ``0`` quando o erro nasceu no SDK, sem resposta (ver ``SdkErrorType``).
        self.status = status
        #: URI estável do tipo do erro, ou um valor de ``SdkErrorType``.
        self.type = type
        self.title = title
        self.detail = detail
        self.instance = instance
        #: Identificador do trace da requisição. Mande junto ao pedir suporte.
        self.trace_id = trace_id
        #: Código legível por máquina presente em alguns erros (``error``).
        self.code = code
        #: Validação (422): mapa campo → mensagens. Renderização: lista com etapa, linha e coluna.
        self.errors = errors
        #: Variáveis de template ausentes ou inválidas no envio.
        self.variable_errors = variable_errors
        self.headers = headers
        #: Corpo da resposta já interpretado, quando houver.
        self.body = body
        super().__init__(_build_message(status, type, title, detail))

    def __repr__(self) -> str:
        return f"PingaError(status={self.status!r}, type={self.type!r}, trace_id={self.trace_id!r})"

    @classmethod
    def from_response(
        cls, status: int, reason: str, headers: Mapping[str, str], text: str
    ) -> "PingaError":
        parsed = try_parse_json(text)
        problem: Optional[dict[str, Any]] = parsed if isinstance(parsed, dict) else None

        def get(key: str) -> Optional[str]:
            return _str(problem.get(key)) if problem is not None else None

        detail = get("detail")
        if detail is None and problem is None and text:
            detail = text[:500]
        variable_errors = problem.get("variable_errors") if problem is not None else None
        return cls(
            status=status,
            type=get("type") or "about:blank",
            title=get("title") or (reason or None),
            detail=detail,
            instance=get("instance"),
            trace_id=get("trace_id"),
            code=get("error"),
            errors=problem.get("errors") if problem is not None else None,
            variable_errors=variable_errors if isinstance(variable_errors, list) else None,
            headers=headers,
            body=parsed if parsed is not None else (text or None),
        )


def _build_message(status: int, type: str, title: Optional[str], detail: Optional[str]) -> str:
    head = f"{status} {title or type}" if status > 0 else (title or type)
    return f"{head}: {detail}" if detail else head


def _str(value: Any) -> Optional[str]:
    return value if isinstance(value, str) and value else None



def try_parse_json(text: str) -> Any:
    if not text:
        return None
    try:
        return json.loads(text)
    except ValueError:
        return None
