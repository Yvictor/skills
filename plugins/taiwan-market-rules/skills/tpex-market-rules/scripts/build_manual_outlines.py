#!/usr/bin/env python3
"""Build compact, source-derived outlines for every TPEx document."""

from __future__ import annotations

import re

from knowledge_common import ROOT, clean, load_rows, text_lines


HEADING = re.compile(r"^(?:第.{1,8}[章節]|[壹貳參肆伍陸柒捌玖拾一二三四五六七八九十]+[、.]|\d+(?:\.\d+){0,3}\s).{2,100}$")


def main() -> int:
    manifest, extraction = load_rows()
    out = ["# TPEx Document Outlines", "", "Heading-like lines extracted from every document. Read the full text before relying on a field value or rule.", ""]
    for item in manifest:
        report = extraction[item["index"]]
        candidates = [(n, line) for n, line in text_lines(report["text_file"]) if HEADING.match(line) or ("\t" in line and len(line) < 120)]
        out.extend([f"## {int(item['index']):03d}. {clean(item['title'])}", "", f"- Category: `{item['category']}`", f"- Updated/effective: {clean(item.get('updated', '')) or 'not stated'}", f"- Full text: `{report['text_file']}`", ""])
        if candidates:
            out.extend(f"- L{number}: {line}" for number, line in candidates[:30])
        else:
            out.append("- No heading pattern detected; inspect the full extracted text.")
        out.append("")
    (ROOT / "references/manual-outlines.md").write_text("\n".join(out), encoding="utf-8")
    print(f"Built outlines for {len(manifest)} TPEx documents")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
