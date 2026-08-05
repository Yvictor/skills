#!/usr/bin/env python3
"""Audit cross-market routing coverage and checked-in corpus counts."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT.parent
EXPECTED = {"twse-market-rules": 48, "tpex-market-rules": 100, "taifex-market-rules": 180}


def main() -> int:
    matrix = (ROOT / "references/routing-matrix.md").read_text(encoding="utf-8")
    system_map = (ROOT / "references/cross-market-system-map.md").read_text(encoding="utf-8")
    errors: list[str] = []
    for name, count in EXPECTED.items():
        child = SKILLS / name
        manifest_path = child / "references/source-manifest.json"
        if not (child / "SKILL.md").exists() or not manifest_path.exists():
            errors.append(f"missing child skill or manifest: {name}")
            continue
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if len(manifest) != count:
            errors.append(f"{name}: expected {count} snapshot rows, found {len(manifest)}")
        for reference in ["manual-index.md", "manual-domain-matrix.md", "broker-exchange-integration.md"]:
            if not (child / "references" / reference).exists():
                errors.append(f"{name}: missing {reference}")
        if name not in matrix:
            errors.append(f"routing matrix does not name {name}")
    for term in ["借券賣出", "股票期貨", "錯帳", "違約", "API", "48 broker-operation", "100 system", "180 technical"]:
        if term not in matrix:
            errors.append(f"routing matrix missing boundary: {term}")
    if "```mermaid" not in system_map or "position → margin → clearing/settlement" not in system_map:
        errors.append("cross-market system map is incomplete")
    if errors:
        print("Router audit failed:\n- " + "\n- ".join(errors))
        return 1
    print("Router audit passed: TWSE 48, TPEx 100, and TAIFEX 180 source snapshots are connected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
