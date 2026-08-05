#!/usr/bin/env python3
"""Audit TAIFEX all-source QA coverage, routes, and evidence."""

from __future__ import annotations

import json

from knowledge_common import ROOT, clean


def main() -> int:
    manifest = json.loads((ROOT / "references/source-manifest.json").read_text(encoding="utf-8"))
    rows = []
    for line in (ROOT / "references/knowledge-qa-180.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("| "):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if cells[0] not in {"ID", "---"}:
                rows.append(cells)
    errors: list[str] = []
    if len(rows) != len(manifest):
        errors.append(f"QA rows {len(rows)} != manifest {len(manifest)}")
    if [row[0] for row in rows] != [f"{n:03d}" for n in range(1, len(manifest) + 1)]:
        errors.append("IDs are not contiguous")
    for row in rows:
        if len(row) != 5:
            errors.append(f"bad column count: {row[0]}")
            continue
        item_id, question, answer, evidence, route = row
        if not question.endswith("？") or not answer:
            errors.append(f"bad question/answer: {item_id}")
        if not (ROOT / "references" / route).exists():
            errors.append(f"missing route: {item_id} {route}")
        source, remainder = evidence.strip("`").split(" via ", 1)
        text_ref, quote = remainder.split(" - ", 1)
        text_file = text_ref.rsplit(" line ", 1)[0]
        if not (ROOT / source).exists() or not (ROOT / text_file).exists():
            errors.append(f"missing evidence file: {item_id}")
        elif quote not in clean((ROOT / text_file).read_text(encoding="utf-8", errors="replace")):
            errors.append(f"non-verbatim evidence: {item_id}")
    if errors:
        print("QA audit failed:\n- " + "\n- ".join(errors))
        return 1
    print(f"QA audit passed: {len(rows)}/{len(manifest)} source files have valid routes and evidence.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
