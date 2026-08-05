#!/usr/bin/env python3
"""Build compact source-derived outlines for all TAIFEX documents."""

from __future__ import annotations

import re

from knowledge_common import ROOT, clean, load_rows, text_lines


HEADING = re.compile(r"^(?:第.{1,12}[章節條款]|[壹貳參肆伍陸柒捌玖拾一二三四五六七八九十]+[、.]|\d+(?:\.\d+){0,4}\s).{2,120}$")


def main() -> int:
    manifest, extraction = load_rows()
    out = ["# TAIFEX Document Outlines", "", "Heading-like lines from every extracted document. Use them for routing, then read the full source context.", ""]
    for item in manifest:
        report = extraction[item["index"]]
        lines = [(n, line) for n, line in text_lines(report["text_file"]) if HEADING.match(line)]
        out.extend([f"## {int(item['index']):03d}. {clean(item['title'])}", "", f"- Category: `{item['category']}`", f"- Updated: {clean(item.get('updated', '')) or 'not stated'}", f"- Full text: `{report['text_file']}`", ""])
        out.extend(f"- L{n}: {line}" for n, line in lines[:30])
        if not lines:
            out.append("- No heading pattern detected; inspect the full text.")
        out.append("")
    (ROOT / "references/manual-outlines.md").write_text("\n".join(out), encoding="utf-8")
    print(f"Built outlines for {len(manifest)} TAIFEX documents")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
