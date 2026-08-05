#!/usr/bin/env python3
"""Audit TPEx QA count, IDs, routes, sources, and verbatim evidence."""

from __future__ import annotations

from pathlib import Path

from knowledge_common import ROOT, clean


def main() -> int:
    qa = ROOT / "references/knowledge-qa-100.md"
    rows = []
    for line in qa.read_text(encoding="utf-8").splitlines():
        if line.startswith("| "):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if cells[0] not in {"ID", "---"}:
                rows.append(cells)
    errors: list[str] = []
    if len(rows) != 100:
        errors.append(f"expected 100 rows, found {len(rows)}")
    if [r[0] for r in rows] != [f"{n:03d}" for n in range(1, 101)]:
        errors.append("IDs are not exactly 001..100")
    for row in rows:
        if len(row) != 5:
            errors.append(f"bad column count for {row[0]}")
            continue
        item_id, question, answer, evidence, route = row
        if not question.endswith("？") or not answer:
            errors.append(f"bad question/answer for {item_id}")
        if not (ROOT / "references" / route).exists():
            errors.append(f"missing route for {item_id}: {route}")
        payload = evidence.strip("`")
        source, remainder = payload.split(" via ", 1)
        text_file, quoted = remainder.split(" - ", 1)
        text_file = text_file.rsplit(" line ", 1)[0]
        if not (ROOT / source).exists() or not (ROOT / text_file).exists():
            errors.append(f"missing source/evidence file for {item_id}")
        elif quoted not in clean((ROOT / text_file).read_text(encoding="utf-8", errors="replace")):
            errors.append(f"evidence is not verbatim for {item_id}")
    if errors:
        print("QA audit failed:\n- " + "\n- ".join(errors))
        return 1
    print("QA audit passed: 100/100 original files covered with valid routes and verbatim evidence.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
