#!/usr/bin/env python3
"""Build one evidence-backed QA coverage item per TAIFEX source file."""

from __future__ import annotations

from knowledge_common import ROOT, clean, evidence_anchors, guide_for, load_rows


def main() -> int:
    manifest, extraction = load_rows()
    out = ["# TAIFEX Knowledge QA 180", "", "One coverage question per original official attachment. Answers are normalized verbatim anchors from extracted text; the original attachment remains authoritative.", "", "| ID | Question | Answer | Source evidence | Route |", "| --- | --- | --- | --- | --- |"]
    for item in manifest:
        report = extraction[item["index"]]
        anchors = evidence_anchors(report["text_file"], 1)
        if not anchors:
            raise SystemExit(f"no evidence anchor for {item['index']}: {item['title']}")
        line, answer = anchors[0]
        question = f"在 TAIFEX 官方文件「{clean(item['title'])}」中，可直接辨識其契約、交易、結算、介面或作業範圍的一項證據是什麼？"
        evidence = f"{item['file']} via {report['text_file']} line {line} - {answer}"
        out.append(f"| {int(item['index']):03d} | {question} | {answer} | `{evidence}` | {guide_for(item)} |")
    (ROOT / "references/knowledge-qa-180.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Built {len(manifest)} original-source QA items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
