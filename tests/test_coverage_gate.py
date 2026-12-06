from __future__ import annotations

import json
import sys
from pathlib import Path

from pinga._operations import OPERATIONS, OperationSpec

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from coverage_gate import check_coverage, find_used_operations, read_contract  # noqa: E402

CONFIG = {"scope": {"tags": ["Envio"]}, "exclusions": []}


def contract(*ops: tuple[str, str, str, str, bool]) -> dict:  # type: ignore[type-arg]
    paths: dict = {}  # type: ignore[type-arg]
    for op_id, method, path, tag, idem in ops:
        params = [{"in": "header", "name": "Idempotency-Key"}] if idem else []
        paths.setdefault(path, {})[method.lower()] = {"operationId": op_id, "tags": [tag], "parameters": params}
    return {"paths": paths}


def test_gate_verde_contra_o_contrato_vendorizado() -> None:
    document = json.loads((ROOT / "openapi" / "openapi-public.json").read_text(encoding="utf-8"))
    config = json.loads((ROOT / "sdk-coverage.json").read_text(encoding="utf-8"))
    sources = [p.read_text(encoding="utf-8") for p in (ROOT / "src" / "pinga" / "resources").glob("*.py")]
    report = check_coverage(read_contract(document), OPERATIONS, find_used_operations(sources), config)
    assert report.failures == []
    assert report.covered == report.in_scope == 42


def test_operacao_do_escopo_sem_metodo() -> None:
    c = read_contract(contract(("sendEmail", "POST", "/v1/emails", "Envio", True), ("novo", "GET", "/v1/x", "Envio", False)))
    reg = {"sendEmail": OperationSpec("POST", "/v1/emails", True)}
    report = check_coverage(c, reg, {"sendEmail"}, CONFIG)
    assert any(f.startswith("novo (GET /v1/x, Envio)") for f in report.failures)


def test_divergencia_de_metodo_path_e_idempotencia() -> None:
    c = read_contract(contract(("sendEmail", "POST", "/v1/emails", "Envio", True)))
    reg = {"sendEmail": OperationSpec("PUT", "/v1/email", False)}
    failures = check_coverage(c, reg, {"sendEmail"}, CONFIG).failures
    assert any("o contrato diz POST /v1/emails" in f for f in failures)
    assert any("não manda Idempotency-Key" in f for f in failures)


def test_operacao_removida_e_entrada_sem_uso() -> None:
    c = read_contract(contract(("sendEmail", "POST", "/v1/emails", "Envio", True)))
    reg = {"sendEmail": OperationSpec("POST", "/v1/emails", True), "velha": OperationSpec("GET", "/v1/v", False)}
    failures = check_coverage(c, reg, {"fantasma"}, CONFIG).failures
    assert any("velha: o SDK tem método para uma operação que não existe" in f for f in failures)
    assert any("sendEmail: está no registro, mas nenhum método" in f for f in failures)
    assert any("fantasma: um método chama uma operação que não está no registro" in f for f in failures)


def test_exclusoes() -> None:
    c = read_contract(contract(("sendEmail", "POST", "/v1/emails", "Envio", True), ("fora", "GET", "/v1/f", "Outra", False)))
    config = {
        "scope": {"tags": ["Envio", "Inexistente"]},
        "exclusions": [
            {"operationId": "sendEmail", "reason": ""},
            {"operationId": "fora", "reason": "x"},
            {"operationId": "sumiu", "reason": "x"},
        ],
    }
    failures = check_coverage(c, {}, set(), config).failures
    assert 'Tag de escopo "Inexistente" não existe no contrato.' in failures
    assert "sendEmail: exclusão sem motivo." in failures
    assert any(f.startswith("fora: exclusão de uma operação fora do escopo") for f in failures)
    assert any(f.startswith("sumiu: exclusão de uma operação que não existe mais") for f in failures)


def test_find_used_operations() -> None:
    source = 'self._http._request(  # type: ignore\n    "sendEmail", body=x)\nself._http._paginate("listX", query=q)'
    assert find_used_operations([source]) == {"sendEmail", "listX"}
