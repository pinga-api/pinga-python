"""Lógica do gate de cobertura SDK × contrato, separada da CLI (scripts/check_coverage.py) para
poder ser testada.

O desenho é o mesmo do SDK TypeScript (pinga-node):
  1. o SDK declara, num registro, cada operationId que cobre, com método, path e se manda
     Idempotency-Key (src/pinga/_operations.py);
  2. o gate lê o contrato publicado (openapi-public.json) e um arquivo de escopo
     (sdk-coverage.json: tags obrigatórias + exclusões justificadas);
  3. falha quando uma operação do escopo não tem método, quando um método aponta para uma
     operação que não existe mais (ou mudou de método, path ou idempotência), quando uma
     entrada do registro não é usada por nenhum método, e quando uma exclusão está vencida.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping

METHODS = ("get", "post", "put", "patch", "delete")


@dataclass(frozen=True)
class ContractOperation:
    operation_id: str
    method: str
    path: str
    tag: str | None
    idempotent: bool


@dataclass
class CoverageReport:
    failures: list[str] = field(default_factory=list)
    in_scope: int = 0
    covered: int = 0
    excluded: int = 0
    out_of_scope_covered: list[str] = field(default_factory=list)


def read_contract(document: Mapping[str, Any]) -> dict[str, ContractOperation]:
    operations: dict[str, ContractOperation] = {}
    for path, item in document["paths"].items():
        for method in METHODS:
            operation = item.get(method)
            if not operation or not operation.get("operationId"):
                continue
            tags = operation.get("tags") or []
            operations[operation["operationId"]] = ContractOperation(
                operation_id=operation["operationId"],
                method=method.upper(),
                path=path,
                tag=tags[0] if tags else None,
                idempotent=any(
                    p.get("in") == "header" and str(p.get("name", "")).lower() == "idempotency-key"
                    for p in operation.get("parameters") or []
                ),
            )
    return operations


def check_coverage(
    contract: Mapping[str, ContractOperation],
    registry: Mapping[str, Any],
    used_by_methods: set[str],
    config: Mapping[str, Any],
) -> CoverageReport:
    """``registry`` mapeia operationId → objeto com ``method``, ``path`` e ``idempotent``."""
    report = CoverageReport()
    failures = report.failures
    scope = set(config["scope"]["tags"])
    excluded = {e["operationId"]: e.get("reason", "") for e in config.get("exclusions", [])}

    for tag in scope:
        if not any(op.tag == tag for op in contract.values()):
            failures.append(f'Tag de escopo "{tag}" não existe no contrato.')

    for operation_id, entry in registry.items():
        operation = contract.get(operation_id)
        if operation is None:
            failures.append(f"{operation_id}: o SDK tem método para uma operação que não existe mais no contrato.")
            continue
        if operation.method != entry.method or operation.path != entry.path:
            failures.append(
                f"{operation_id}: o SDK chama {entry.method} {entry.path}, o contrato diz {operation.method} {operation.path}."
            )
        if operation.idempotent != entry.idempotent:
            failures.append(
                f"{operation_id}: o SDK {'manda' if entry.idempotent else 'não manda'} Idempotency-Key, "
                f"o contrato {'declara' if operation.idempotent else 'não declara'} o header."
            )
        if operation_id not in used_by_methods:
            failures.append(f"{operation_id}: está no registro, mas nenhum método do SDK a chama.")

    for operation_id in sorted(used_by_methods):
        if operation_id not in registry:
            failures.append(f"{operation_id}: um método chama uma operação que não está no registro.")

    for operation_id, reason in excluded.items():
        if not str(reason or "").strip():
            failures.append(f"{operation_id}: exclusão sem motivo.")
        operation = contract.get(operation_id)
        if operation is None:
            failures.append(f"{operation_id}: exclusão de uma operação que não existe mais no contrato. Remova a entrada.")
        elif (operation.tag or "") not in scope:
            failures.append(f"{operation_id}: exclusão de uma operação fora do escopo. Remova a entrada.")
        if operation_id in registry:
            failures.append(f"{operation_id}: excluída, mas o SDK já a cobre. Remova a exclusão.")

    for operation in contract.values():
        if (operation.tag or "") not in scope:
            continue
        report.in_scope += 1
        if operation.operation_id in registry:
            report.covered += 1
        elif operation.operation_id not in excluded:
            failures.append(
                f"{operation.operation_id} ({operation.method} {operation.path}, {operation.tag}): "
                "operação do escopo sem método no SDK."
            )

    report.excluded = len(excluded)
    report.out_of_scope_covered = [op_id for op_id in registry if op_id in contract and (contract[op_id].tag or "") not in scope]
    return report


_USED = re.compile(r"\b_(?:request|paginate)\(\s*(?:#[^\n]*\n\s*)?\"(\w+)\"")


def find_used_operations(sources: Iterable[str]) -> set[str]:
    """operationIds que os métodos de recurso passam a ``_request(...)`` ou ``_paginate(...)``."""
    used: set[str] = set()
    for source in sources:
        used.update(_USED.findall(source))
    return used
