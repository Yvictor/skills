#!/usr/bin/env python3
"""Build all-source TAIFEX manual, topic, and domain indexes."""

from __future__ import annotations

from collections import defaultdict

from knowledge_common import CATEGORY_DOMAIN, ROOT, clean, guide_for, load_rows


def main() -> int:
    manifest, extraction = load_rows()
    index = ["# TAIFEX Official Document Index", "", "All downloaded official documents, including versions, source pages, extracted text, and hash prefixes.", "", "| # | Category | Official document | Updated | Extracted text | SHA-256 |", "| ---: | --- | --- | --- | --- | --- |"]
    matrix = ["# TAIFEX Manual Domain Matrix", "", "This all-source matrix assigns every attachment to its owning derivatives lifecycle domain. It does not replace exact source lookup.", "", "| # | Document | Owning domain | Operational role | Boundary | Next reference |", "| ---: | --- | --- | --- | --- | --- |"]
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for item in manifest:
        report = extraction[item["index"]]
        title = clean(item["title"])
        updated = clean(item.get("updated", "")) or "not stated"
        next_ref = guide_for(item)
        domain = CATEGORY_DOMAIN.get(item["category"], "其他")
        index.append(f"| {int(item['index']):03d} | {item['category']} | {title} | {updated} | `{report['text_file']}` | `{item['sha256'][:12]}` |")
        matrix.append(f"| {int(item['index']):03d} | {title} | {domain} | Official source for the named contract, procedure, interface, rule, or form. | Do not substitute TWSE/TPEx securities workflows or a different TAIFEX lifecycle layer. | `{next_ref}` |")
        grouped[item["category"]].append(item)
    topics = ["# TAIFEX Topic Map", "", "Choose the owning lifecycle and interface first. Search exact source text after routing.", "", "```bash", 'rg -n "<term>" assets/extracted-text', "```", ""]
    for category, items in grouped.items():
        topics.extend([f"## {category}: {CATEGORY_DOMAIN.get(category, '其他')}", ""])
        for item in items:
            report = extraction[item["index"]]
            topics.append(f"- `{int(item['index']):03d}` {clean(item['title'])} → `{guide_for(item)}` → `{report['text_file']}`")
        topics.append("")
    (ROOT / "references/manual-index.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    (ROOT / "references/manual-domain-matrix.md").write_text("\n".join(matrix) + "\n", encoding="utf-8")
    (ROOT / "references/topic-map.md").write_text("\n".join(topics), encoding="utf-8")
    print(f"Indexed {len(manifest)} TAIFEX documents across {len(grouped)} categories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
