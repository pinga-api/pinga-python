"""Executa os blocos de código Python do README contra um mock local da API."""

from __future__ import annotations

import ast
import json
import os
import re
import threading
import traceback
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any, Iterator

import pytest

README = Path(__file__).parent.parent / "README.md"
FENCE = re.compile(r"^```python\n(.*?)^```", re.S | re.M)
NEEDS_EXTRA_DEPS = "from flask import"  # o exemplo de webhook exige o Flask
EXPECTED_EXECUTED_BLOCKS = 8


def python_blocks(text: str) -> list[tuple[int, str]]:
    return [(text.count("\n", 0, m.start()) + 1, m.group(1)) for m in FENCE.finditer(text)]


class Handler(BaseHTTPRequestHandler):
    def _reply(self) -> None:
        self.rfile.read(int(self.headers.get("Content-Length") or 0))
        body = json.dumps(
            {
                "id": "x1",
                "delivery_id": "d1",
                "data": [],
                "has_more": False,
                # emails.validate
                "email": "ana@exemplo.com.br",
                "result": "deliverable",
                "reason": None,
                "suggestion": None,
            }
        ).encode()
        self.send_response(202)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = _reply

    def log_message(self, *args: Any) -> None:
        pass


@pytest.fixture
def mock_api(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    server = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    monkeypatch.setenv("PINGA_BASE_URL", f"http://127.0.0.1:{server.server_port}")
    monkeypatch.setenv("PINGA_API_KEY", "pg_test_abcdefghijklmnopqrstuvwxyz012345")
    yield
    server.shutdown()
    server.server_close()


def compile_block(line: int, code: str) -> Any:
    filename = f"README.md:{line}"
    try:
        tree = ast.parse(code, filename)
    except SyntaxError as error:
        raise AssertionError(
            f"bloco do README na linha {line} não compila em README.md:{line + (error.lineno or 1)}: {error!r}"
        ) from error
    ast.increment_lineno(tree, line)  # o código começa na linha seguinte à cerca
    return compile(tree, filename, "exec")


def run_blocks(blocks: list[tuple[int, str]]) -> None:
    # o exemplo de configuração cita a URL de produção: nunca bater nela no teste
    base = os.environ["PINGA_BASE_URL"]
    namespace: dict[str, Any] = {"__name__": "readme"}
    for line, code in blocks:
        code = code.replace("https://api.pinga.api.br", base)
        filename = f"README.md:{line}"
        compiled = compile_block(line, code)
        try:
            exec(compiled, namespace)
        except Exception as error:
            frames = [f for f in traceback.extract_tb(error.__traceback__) if f.filename == filename]
            where = f"README.md:{frames[-1].lineno}" if frames else filename
            raise AssertionError(f"bloco do README na linha {line} falhou em {where}: {error!r}") from error


def test_readme_blocks_run_unedited(mock_api: None) -> None:
    all_blocks = python_blocks(README.read_text())
    for line, code in all_blocks:  # compila todos, inclusive o do Flask, que não é executado
        compile_block(line, code)
    blocks = [b for b in all_blocks if NEEDS_EXTRA_DEPS not in b[1]]
    assert len(blocks) == EXPECTED_EXECUTED_BLOCKS
    assert len(all_blocks) == EXPECTED_EXECUTED_BLOCKS + 1  # + o bloco do Flask
    run_blocks(blocks)


def test_flask_block_syntax_error_cites_readme_line() -> None:
    text = "# t\n\n```python\nfrom flask import Flask\nx = (\n```\n"
    with pytest.raises(AssertionError, match=r"README\.md:\d+.*SyntaxError"):
        compile_block(*python_blocks(text)[0])


def test_broken_block_is_reported_with_its_line(mock_api: None) -> None:
    text = "# t\n\n```python\nprint(variavel_indefinida)\n```\n"
    with pytest.raises(AssertionError, match=r"linha 3 falhou.*NameError"):
        run_blocks(python_blocks(text))


def test_failure_cites_absolute_readme_line(mock_api: None) -> None:
    # a cerca abre na linha 3; o código quebrado é a 3a linha do bloco => linha 6 do README
    text = "# t\n\n```python\nx = 1\ny = 2\nprint(variavel_indefinida)\n```\n"
    assert text.splitlines()[5] == "print(variavel_indefinida)"
    with pytest.raises(AssertionError, match=r"falhou em README\.md:6: NameError") as info:
        run_blocks(python_blocks(text))
    assert info.value.__cause__ is not None
    tb = traceback.extract_tb(info.value.__cause__.__traceback__)
    assert [f.lineno for f in tb if f.filename.startswith("README.md")] == [6]
