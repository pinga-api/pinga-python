"""Executa os blocos de código Python do README contra um mock local da API."""

from __future__ import annotations

import json
import os
import re
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any, Iterator

import pytest

README = Path(__file__).parent.parent / "README.md"
FENCE = re.compile(r"^```python\n(.*?)^```", re.S | re.M)
NEEDS_EXTRA_DEPS = "from flask import"  # o exemplo de webhook exige o Flask


def python_blocks(text: str) -> list[tuple[int, str]]:
    return [(text.count("\n", 0, m.start()) + 1, m.group(1)) for m in FENCE.finditer(text)]


class Handler(BaseHTTPRequestHandler):
    def _reply(self) -> None:
        self.rfile.read(int(self.headers.get("Content-Length") or 0))
        body = json.dumps({"id": "x1", "delivery_id": "d1", "data": [], "has_more": False}).encode()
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


def run_blocks(blocks: list[tuple[int, str]]) -> None:
    # o exemplo de configuração cita a URL de produção: nunca bater nela no teste
    base = os.environ["PINGA_BASE_URL"]
    namespace: dict[str, Any] = {"__name__": "readme"}
    for line, code in blocks:
        code = code.replace("https://api.pinga.api.br", base)
        try:
            exec(compile(code, f"README.md:{line}", "exec"), namespace)
        except Exception as error:
            raise AssertionError(f"bloco do README na linha {line} falhou: {error!r}") from error


def test_readme_blocks_run_unedited(mock_api: None) -> None:
    blocks = [b for b in python_blocks(README.read_text()) if NEEDS_EXTRA_DEPS not in b[1]]
    assert len(blocks) >= 6
    run_blocks(blocks)


def test_broken_block_is_reported_with_its_line(mock_api: None) -> None:
    text = "# t\n\n```python\nprint(variavel_indefinida)\n```\n"
    with pytest.raises(AssertionError, match=r"linha 3 falhou.*NameError"):
        run_blocks(python_blocks(text))
