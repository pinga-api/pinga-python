"""Gera src/pinga/resources/_async.py a partir de _sync.py.

Os recursos assíncronos têm a mesma superfície dos síncronos: só muda o transporte. Para não manter
duas cópias à mão, este script reescreve o arquivo síncrono:

* ``SyncHttpClient`` → ``AsyncHttpClient`` e ``SyncPage`` → ``AsyncPager``;
* método que chama ``_request`` vira ``async def`` e aguarda a chamada;
* método que chama ``_paginate`` continua síncrono e devolve ``AsyncPager`` (``await`` dá a primeira
  página, ``async for`` percorre todas).

Uso: ``python scripts/generate_async.py`` (``--check`` falha se o arquivo commitado divergir).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "src" / "pinga" / "resources" / "_sync.py"
TARGET = ROOT / "src" / "pinga" / "resources" / "_async.py"

HEADER = '''"""Recursos do cliente assíncrono.

Gerado por scripts/generate_async.py a partir de _sync.py. Não edite à mão.
"""
'''


def convert(source: str) -> str:
    body = source.split('"""', 2)[2]  # descarta a docstring do módulo síncrono
    body = body.replace("SyncHttpClient", "AsyncHttpClient").replace("SyncPage", "AsyncPager")
    lines = body.split("\n")
    out: list[str] = []
    method_start: int | None = None
    for line in lines:
        if re.match(r"    def \w+\(", line):
            method_start = len(out)
        elif re.match(r"\S", line) or re.match(r"    @", line):
            method_start = None
        if method_start is not None and "self._http._request(" in line:
            out[method_start] = out[method_start].replace("    def ", "    async def ", 1)
            line = line.replace("return self._http._request(", "return await self._http._request(")
            if "await self._http._request(" not in line:
                line = line.replace("self._http._request(", "await self._http._request(")
        out.append(line)
    return HEADER + "\n".join(out)


def main() -> int:
    generated = convert(SOURCE.read_text(encoding="utf-8"))
    if "--check" in sys.argv:
        if TARGET.read_text(encoding="utf-8") != generated:
            print("src/pinga/resources/_async.py desatualizado: rode python scripts/generate_async.py", file=sys.stderr)
            return 1
        print("src/pinga/resources/_async.py em dia")
        return 0
    TARGET.write_text(generated, encoding="utf-8")
    print("src/pinga/resources/_async.py atualizado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
