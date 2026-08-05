#!/usr/bin/env python3
"""Audit TAIFEX lifecycle guardrails and all-source ownership coverage."""

from __future__ import annotations

import json
import re

from knowledge_common import ROOT


def main() -> int:
    manifest = json.loads((ROOT / "references/source-manifest.json").read_text(encoding="utf-8"))
    exam = (ROOT / "references/expert-self-exam.md").read_text(encoding="utf-8")
    matrix = (ROOT / "references/manual-domain-matrix.md").read_text(encoding="utf-8")
    handbook = (ROOT / "references/broker-exchange-integration.md").read_text(encoding="utf-8")
    feeds = (ROOT / "references/market-data-format-cards.md").read_text(encoding="utf-8")
    mind = (ROOT / "references/taifex-system-mind-map.md").read_text(encoding="utf-8")
    integration = re.findall(r"\| ([AOMCX]\d{2}) \|", exam)
    whole = re.findall(r"\| (W\d{3}) \|", exam)
    errors: list[str] = []
    if len(integration) < 25 or len(set(integration)) != len(integration):
        errors.append(f"bad integration prompts: {len(integration)}")
    if len(whole) != len(manifest) or len(set(whole)) != len(whole):
        errors.append(f"whole-source prompts {len(whole)} != {len(manifest)}")
    for item in manifest:
        if item["title"] not in matrix:
            errors.append(f"matrix missing {item['index']}")
        if item["file"] not in exam:
            errors.append(f"exam missing source {item['index']}")
    for term in ["Order/execution", "Position/risk", "Clearing/settlement", "TMP/FIX sockets", "Operations"]:
        if term not in handbook:
            errors.append(f"handbook missing layer: {term}")
    for term in ["逐筆行情", "客製化商品", "V2.31.0", "V1.11.0"]:
        if term not in feeds:
            errors.append(f"feed cards missing: {term}")
    if "```mermaid" not in mind or "TAIFEX official corpus: 180 attachments" not in mind:
        errors.append("system mind map incomplete")
    if errors:
        print("Expert audit failed:\n- " + "\n- ".join(errors))
        return 1
    print(f"Expert audit passed: {len(integration)} integration and {len(whole)} source prompts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
