"""Gera src/pinga/_generated.py a partir do contrato vendorizado (openapi/openapi-public.json).

Cada schema de ``components.schemas`` vira um ``TypedDict`` com ``total=False``: o tipo descreve o
wire para o editor e o type checker, mas não valida nada em tempo de execução, e campo novo que a
API acrescente simplesmente passa. Usa a forma funcional de ``TypedDict`` porque há campos com nome
de palavra reservada (``from``, ``as``).

Ajuste igual ao do SDK TypeScript: inteiro declarado como ``["integer", "string"]`` (o ASP.NET
aceita ler número como string) é tipado como ``int``, que é o que a API escreve.

    python scripts/generate_types.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CONTRACT = ROOT / "openapi" / "openapi-public.json"
OUTPUT = ROOT / "src" / "pinga" / "_generated.py"

SCALARS = {"string": "str", "integer": "int", "number": "float", "boolean": "bool"}


SCHEMAS: dict[str, Any] = {}


def type_of(schema: Any) -> str:
    if not isinstance(schema, dict):
        return "Any"
    if "$ref" in schema:
        name = schema["$ref"].rsplit("/", 1)[-1]
        target = SCHEMAS.get(name)
        if isinstance(target, dict) and target.get("properties"):
            return repr(name)
        # Schema sem propriedades declaradas (ex.: JsonObject) não vira TypedDict: usa o tipo dele.
        return type_of(target) if isinstance(target, dict) else "Any"
    for key in ("oneOf", "anyOf"):
        if key in schema:
            options = [type_of(s) for s in schema[key] if not (isinstance(s, dict) and s.get("type") == "null")]
            nullable = any(isinstance(s, dict) and s.get("type") == "null" for s in schema[key])
            return wrap(union(options), nullable)
    raw = schema.get("type")
    types = raw if isinstance(raw, list) else [raw] if raw else []
    nullable = "null" in types
    types = [t for t in types if t != "null"]
    if ("integer" in types or "number" in types) and "string" in types:
        types = ["integer" if "integer" in types else "number"]
    parts = []
    for t in types:
        if t in SCALARS:
            parts.append(SCALARS[t])
        elif t == "array":
            parts.append(f"list[{type_of(schema.get('items'))}]")
        elif t == "object":
            extra = schema.get("additionalProperties")
            value = type_of(extra) if isinstance(extra, dict) else "Any"
            parts.append(f"dict[str, {value}]")
    if not parts and "enum" in schema:
        parts.append("str")
    return wrap(union(parts), nullable)


def union(parts: list[str]) -> str:
    unique = list(dict.fromkeys(parts))
    if not unique or "Any" in unique:
        return "Any"
    return unique[0] if len(unique) == 1 else f"Union[{', '.join(unique)}]"


def wrap(inner: str, nullable: bool) -> str:
    return f"Optional[{inner}]" if nullable and inner != "Any" else inner


def generate(contract: dict[str, Any]) -> str:
    schemas: dict[str, Any] = contract.get("components", {}).get("schemas", {})
    SCHEMAS.clear()
    SCHEMAS.update(schemas)
    lines = [
        "# Gerado por scripts/generate_types.py a partir de openapi/openapi-public.json. Não edite à mão.",
        "# ruff: noqa",
        "from __future__ import annotations",
        "",
        "from typing import Any, Optional, TypedDict, Union",
        "",
        "__all__ = [",
        *[f"    {name!r}," for name in sorted(schemas) if schemas[name].get("properties")],
        "]",
    ]
    for name in sorted(schemas):
        props = schemas[name].get("properties")
        if not props:
            continue
        lines += ["", ""]
        description = schemas[name].get("description")
        if description:
            for doc_line in str(description).splitlines():
                lines.append(f"# {doc_line}".rstrip())
        required = schemas[name].get("required") or []
        if required:
            lines.append(f"# Sempre presente na resposta / obrigatório no pedido: {', '.join(required)}.")
        lines.append(f"{name} = TypedDict(")
        lines.append(f"    {name!r},")
        lines.append("    {")
        for field, schema in props.items():
            lines.append(f"        {field!r}: {type_of(schema)},")
        lines.append("    },")
        lines.append("    total=False,")
        lines.append(")")
    return "\n".join(lines) + "\n"


def main() -> int:
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    OUTPUT.write_text(generate(contract), encoding="utf-8")
    print(f"{OUTPUT.relative_to(ROOT)} atualizado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
