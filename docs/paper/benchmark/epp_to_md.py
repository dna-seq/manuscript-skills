# /// script
# requires-python = ">=3.11"
# ///
"""An eLife reviewed preprint's version text as Markdown, without its reviews.

    uv run --script epp_to_md.py MSID VERSION OUT.md [--reviews REVIEWS.md]

Reads https://prod--epp.elifesciences.org/api/preprints/<MSID>v<VERSION> (the platform's own API; bioRxiv refuses
scripted fetches). Writes the title, abstract, body (headings, paragraphs, lists, figure and table captions, tables)
and references to OUT.md. The peer review (assessment, public reviews, author response) goes only to --reviews,
so a run can be given the paper alone and scored against the reviews afterwards.
"""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

API = "https://prod--epp.elifesciences.org/api/preprints/{}v{}"


def inline(node) -> str:
    if node is None:
        return ""
    if isinstance(node, str):
        return node
    if isinstance(node, list):
        return "".join(inline(n) for n in node)
    kind = node.get("type")
    body = inline(node.get("content"))
    if kind == "Cite":
        return f"[{body}]"
    if kind == "CiteGroup":
        return "".join(inline(i) for i in node.get("items", []))
    if kind == "Emphasis":
        return f"*{body}*"
    if kind == "Strong":
        return f"**{body}**"
    if kind == "Superscript":
        return f"^{body}^"
    if kind == "Subscript":
        return f"~{body}~"
    if kind == "Link":
        return f"[{body}]({node.get('target', '')})"
    if kind in ("MathFragment", "MathBlock"):
        return f"${node.get('code') or node.get('text') or body}$"
    return body


def table_md(node) -> list[str]:
    rows = node.get("rows") or []
    out = []
    for i, row in enumerate(rows):
        cells = [inline(c.get("content")).replace("|", "\\|").replace("\n", " ") for c in row.get("cells", [])]
        out.append("| " + " | ".join(cells) + " |")
        if i == 0:
            out.append("|" + "---|" * len(cells))
    return out


def block(node, out: list[str]) -> None:
    if isinstance(node, list):
        for n in node:
            block(n, out)
        return
    if isinstance(node, str):
        out.append(node)
        return
    kind = node.get("type")
    if kind == "Heading":
        out.append("#" * (int(node.get("depth") or 1) + 1) + " " + inline(node.get("content")))
    elif kind == "Paragraph":
        out.append(inline(node.get("content")))
    elif kind == "List":
        for item in node.get("items", []):
            out.append("- " + inline(item.get("content")))
    elif kind in ("Figure", "Table"):
        label = inline(node.get("label"))
        caption = []
        block(node.get("caption") or [], caption)
        caption = [line.lstrip("#").strip() for line in caption]  # a caption's title is no section heading
        out.append(f"**{label}** " + " ".join(caption) if label else " ".join(caption))
        if kind == "Table" or label.lower().startswith("table"):
            rows = table_md(node)
            out.extend(rows or ["[The source gives this table only as an image; its contents are not in this text.]"])
    elif "content" in node:
        block(node["content"], out)


def main() -> None:
    args = sys.argv[1:]
    reviews = None
    if "--reviews" in args:
        i = args.index("--reviews")
        reviews = Path(args[i + 1])
        del args[i:i + 2]
    msid, version, out_path = args
    req = urllib.request.Request(API.format(msid, version), headers={"User-Agent": "manuscript-skills-benchmark"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    art = data["article"]
    doc = art["article"]
    out = [f"# {inline(doc.get('title'))}", ""]
    out += ["## Abstract", ""]
    abstract: list[str] = []
    block(doc.get("abstract") or [], abstract)
    out += [p for a in abstract for p in (a, "")]
    body: list[str] = []
    block(doc.get("content") or [], body)
    out += [p for b in body for p in (b, "")]
    refs = doc.get("references") or []
    if refs:
        out += ["## References", ""]
        for n, ref in enumerate(refs, 1):
            authors = ", ".join(a.get("familyNames", [""])[0] if isinstance(a.get("familyNames"), list) else
                                str(a.get("name", "")) for a in ref.get("authors", [])[:3])
            year = str(ref.get("datePublished", {}).get("value", ""))[:4] if isinstance(ref.get("datePublished"), dict) else ""
            title = inline(ref.get("title"))
            doi = next((i.get("value") for i in ref.get("identifiers", []) if i.get("propertyID") == "https://registry.identifiers.org/registry/doi"), "")
            out.append(f"{n}. {authors} ({year}). {title}." + (f" https://doi.org/{doi}" if doi else ""))
    sys.stdout.reconfigure(encoding="utf-8")
    Path(out_path).write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    if reviews:
        reviews.write_text(json.dumps(art.get("peerReview"), indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{out_path}: {sum(len(x.split()) for x in out)} words; preprint {art.get('preprintDoi')}")


if __name__ == "__main__":
    main()
