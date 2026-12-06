"""Gate de cobertura SDK × contrato. Ver scripts/coverage_gate.py para as regras.

python scripts/check_coverage.py                         # contra openapi/openapi-public.json
python scripts/check_coverage.py --contract <caminho|url>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from coverage_gate import check_coverage, find_used_operations, read_contract  # noqa: E402

from pinga._operations import OPERATIONS  # noqa: E402


def load(source: str) -> str:
    if source.startswith(("http://", "https://")):
        import httpx

        response = httpx.get(source, timeout=30, follow_redirects=True)
        response.raise_for_status()
        return response.text
    return Path(source).read_text(encoding="utf-8")


def main(argv: list[str]) -> int:
    source = str(ROOT / "openapi" / "openapi-public.json")
    if "--contract" in argv:
        index = argv.index("--contract")
        if index + 1 >= len(argv):
            raise SystemExit("--contract exige um caminho ou URL")
        source = argv[index + 1]

    contract = read_contract(json.loads(load(source)))
    config = json.loads((ROOT / "sdk-coverage.json").read_text(encoding="utf-8"))
    sources = [p.read_text(encoding="utf-8") for p in sorted((ROOT / "src" / "pinga" / "resources").glob("*.py"))]
    report = check_coverage(contract, OPERATIONS, find_used_operations(sources), config)

    print(f"Contrato: {source}")
    print(
        f"Escopo ({', '.join(config['scope']['tags'])}): {report.covered}/{report.in_scope} operações cobertas, "
        f"{report.excluded} excluídas."
    )
    if report.out_of_scope_covered:
        print(f"Fora do escopo, também cobertas: {', '.join(report.out_of_scope_covered)}")
    if report.failures:
        print(f"\n{len(report.failures)} falha(s):", file=sys.stderr)
        for failure in report.failures:
            print(f"  - {failure}", file=sys.stderr)
        return 1
    print("Gate de cobertura verde.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
