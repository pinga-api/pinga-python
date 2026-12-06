"""Atualiza a cópia vendorizada do contrato público (openapi/openapi-public.json).

Fonte padrão: https://docs.pinga.api.br/openapi-public.json. Para testar contra um contrato ainda
não publicado, passe um caminho local ou outra URL: ``python scripts/sync_contract.py <fonte>``.
Depois, rode ``python scripts/generate_types.py``.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = "https://docs.pinga.api.br/openapi-public.json"


def main(argv: list[str]) -> int:
    source = argv[0] if argv else DEFAULT_SOURCE
    if source.startswith(("http://", "https://")):
        response = httpx.get(source, timeout=30, follow_redirects=True)
        if response.status_code != 200:
            raise SystemExit(f"{source} respondeu {response.status_code}")
        raw = response.content
    else:
        raw = Path(source).read_bytes()
    try:
        contract = json.loads(raw)
    except ValueError as error:
        raise SystemExit(f"{source} não devolveu JSON: {error}") from None
    if not contract.get("openapi") or not contract.get("paths"):
        raise SystemExit(f"{source} não parece um documento OpenAPI")
    # Grava os bytes como vieram: a cópia fica idêntica ao artefato publicado.
    (ROOT / "openapi" / "openapi-public.json").write_bytes(raw)
    print(f"openapi/openapi-public.json atualizado a partir de {source}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
