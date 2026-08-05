#!/usr/bin/env python3
"""Build complete TPEx manual, topic, and domain indexes."""

from __future__ import annotations

from collections import defaultdict

from knowledge_common import ROOT, clean, guide_for, load_rows, route


def main() -> int:
    manifest, extraction = load_rows()
    index = [
        "# TPEx Official Document Index", "",
        "All 100 selected official TPEx documents are listed here. Attachment hashes are snapshots; use the source page to check later revisions.", "",
        "| # | Category | Official document | Updated/effective | Extracted text | SHA-256 |", "| ---: | --- | --- | --- | --- | --- |",
    ]
    matrix = [
        "# TPEx Manual Domain Matrix", "",
        "This is the all-source coverage matrix. It assigns every downloaded document to an owning system and a synthesized reference; it does not make similarly named TWSE or TAIFEX workflows equivalent.", "",
        "| # | Official document | Owning domain | Operational role | Do not confuse with | Next reference |", "| ---: | --- | --- | --- | --- | --- |",
    ]
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for item in manifest:
        report = extraction[item["index"]]
        domain, _default_ref = route(item["category"])
        next_ref = guide_for(item)
        title = clean(item["title"])
        updated = clean(item.get("updated", "")) or "not stated"
        index.append(f"| {int(item['index']):03d} | {item['category']} | {title} | {updated} | `{report['text_file']}` | `{item['sha256'][:12]}` |")
        role = f"Authoritative TPEx {domain} document for the procedures, fields, formats, or forms named in its title."
        matrix.append(f"| {int(item['index']):03d} | {title} | {domain} | {role} | TWSE centralized-market or TAIFEX rules with similar terminology | `{next_ref}` |")
        grouped[item["category"]].append(item)

    topics = [
        "# TPEx Topic Map", "",
        "Route by market/system first, then search the listed extracted files. Current and future-effective versions are both retained; select by effective date.", "",
        "```bash", 'rg -n "<term>" assets/extracted-text', "```", "",
    ]
    for category, items in grouped.items():
        domain, next_ref = route(category)
        topics.extend([f"## {category}: {domain}", "", f"Synthesis: `{next_ref}`", ""])
        for item in items:
            report = extraction[item["index"]]
            topics.append(f"- `{int(item['index']):03d}` {clean(item['title'])} → `{report['text_file']}`")
        topics.append("")

    (ROOT / "references/manual-index.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    (ROOT / "references/manual-domain-matrix.md").write_text("\n".join(matrix) + "\n", encoding="utf-8")
    (ROOT / "references/topic-map.md").write_text("\n".join(topics) + "\n", encoding="utf-8")
    print(f"Indexed {len(manifest)} TPEx documents across {len(grouped)} categories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
