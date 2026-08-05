#!/usr/bin/env python3
"""Audit TPEx expert exam and whole-source coverage matrix."""

from __future__ import annotations

import json
import re

from knowledge_common import ROOT


def main() -> int:
    exam = (ROOT / "references/expert-self-exam.md").read_text(encoding="utf-8")
    matrix = (ROOT / "references/manual-domain-matrix.md").read_text(encoding="utf-8")
    integration_guide = (ROOT / "references/broker-exchange-integration.md").read_text(encoding="utf-8")
    feed_cards = (ROOT / "references/market-data-format-cards.md").read_text(encoding="utf-8")
    mind_map = (ROOT / "references/tpex-broker-mind-map.md").read_text(encoding="utf-8")
    manifest = json.loads((ROOT / "references/source-manifest.json").read_text(encoding="utf-8"))
    integration = re.findall(r"\| ([ASP]\d{2}) \|", exam)
    whole = re.findall(r"\| (W\d{3}) \|", exam)
    errors: list[str] = []
    if len(integration) < 15 or len(set(integration)) != len(integration):
        errors.append(f"bad integration coverage: {len(integration)}")
    if len(whole) != len(manifest) or len(set(whole)) != len(whole):
        errors.append(f"whole-source prompts {len(whole)} != manifest {len(manifest)}")
    for item in manifest:
        if item["title"] not in matrix:
            errors.append(f"matrix missing {item['index']}: {item['title']}")
        if item["file"] not in exam:
            errors.append(f"exam missing source {item['index']}: {item['file']}")
    for term in ["owning system", "未來版本", "借券", "補正借券", "FIX", "TCP/IP", "raw message/file"]:
        if term not in exam:
            errors.append(f"missing guardrail term: {term}")
    for term in ["Business workflow", "Application protocol", "Transport/session", "Market-data distribution", "Operations and reconciliation"]:
        if term not in integration_guide:
            errors.append(f"integration guide missing layer: {term}")
    if sum(1 for item in manifest if item["category"] == "market-data" and item["title"] in feed_cards) != 9:
        errors.append("market-data cards do not cover all 9 feed sources")
    if "```mermaid" not in mind_map or "TPEx official corpus: 100 attachments" not in mind_map:
        errors.append("mind map is missing corpus architecture")
    if errors:
        print("Expert exam audit failed:\n- " + "\n- ".join(errors))
        return 1
    print(f"Expert exam audit passed: {len(integration)} integration prompts and {len(whole)} source prompts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
