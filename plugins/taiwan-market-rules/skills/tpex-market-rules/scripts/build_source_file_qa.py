#!/usr/bin/env python3
"""Build a 100-item QA bank with one evidence-backed item per source file."""

from __future__ import annotations

from knowledge_common import ROOT, clean, evidence_anchors, guide_for, load_rows


def main() -> int:
    manifest, extraction = load_rows()
    if len(manifest) != 100:
        raise SystemExit(f"expected 100 source documents, found {len(manifest)}")
    out = [
        "# TPEx Knowledge QA 100", "",
        "One coverage question is generated for every original official attachment. Answers are verbatim evidence anchors from the extracted representation; the original file remains authoritative.", "",
        "| ID | Question | Answer | Source evidence | Route |", "| --- | --- | --- | --- | --- |",
    ]
    for item in manifest:
        report = extraction[item["index"]]
        anchors = evidence_anchors(report["text_file"], 1)
        if not anchors:
            raise SystemExit(f"no evidence anchor for {item['index']}: {item['title']}")
        line_no, answer = anchors[0]
        next_ref = guide_for(item)
        question = f"在 TPEx 官方文件「{clean(item['title'])}」中，可直接辨識其作業、格式或適用範圍的一項證據是什麼？"
        evidence = f"{item['file']} via {report['text_file']} line {line_no} - {answer}"
        out.append(f"| {int(item['index']):03d} | {question} | {answer} | `{evidence}` | {next_ref} |")
    (ROOT / "references/knowledge-qa-100.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("Built 100 source-covered TPEx QA items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
