from __future__ import annotations

import re
import sys
from pathlib import Path

import pinga

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import generate_async  # noqa: E402
import generate_types  # noqa: E402


def test_versao_igual_ao_pyproject() -> None:
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version = "([^"]+)"', text, re.M)
    assert match and match.group(1) == pinga.VERSION == pinga.__version__


def test_py_typed_presente() -> None:
    assert (ROOT / "src" / "pinga" / "py.typed").exists()


def test_recursos_assincronos_em_dia_com_os_sincronos() -> None:
    expected = generate_async.convert(generate_async.SOURCE.read_text(encoding="utf-8"))
    assert generate_async.TARGET.read_text(encoding="utf-8") == expected, "rode python scripts/generate_async.py"


def test_tipos_gerados_em_dia_com_o_contrato() -> None:
    import json

    expected = generate_types.generate(json.loads(generate_types.CONTRACT.read_text(encoding="utf-8")))
    assert generate_types.OUTPUT.read_text(encoding="utf-8") == expected, "rode python scripts/generate_types.py"
