# /// script
# requires-python = ">=3.11"
# ///
"""A PubMed Central article's text as Markdown, with every mark of its later retraction left out.

    uv run --script pmc_to_md.py PMCID OUT.md

Reads the article's JATS XML from NCBI's E-utilities (efetch, db=pmc) and writes the title, abstract, body (section
headings, paragraphs, lists, figure and table captions, tables) and references. Links to a retraction notice
(`related-article` of type retraction-forward), notes and any paragraph or title that mentions a retraction are left
out, so a blind run reads the article as it was published. Prints what it left out.
"""

from __future__ import annotations

import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={}&rettype=xml"
RETRACTION = re.compile(r"retract", re.IGNORECASE)


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def text_of(node: ET.Element) -> str:
    """Inline text with emphasis, superscripts and cross-references kept as Markdown-ish marks."""
    parts = [node.text or ""]
    for child in node:
        tag, inner = local(child.tag), text_of(child)
        if tag in ("italic",):
            parts.append(f"*{inner}*")
        elif tag in ("bold",):
            parts.append(f"**{inner}**")
        elif tag == "sup":
            parts.append(f"^{inner}^")
        elif tag == "xref" and child.get("ref-type") == "bibr":
            # A numbered citation is bracketed; an author-year one ("Diessel 2004", "2004") stays as the paper prints it.
            numbered = re.fullmatch(r"\d+(?:\s*[-–,]\s*\d+)*", inner) and not re.fullmatch(r"(?:1[89]|20)\d{2}[a-z]?", inner)
            parts.append(f"[{inner}]" if numbered and not inner.startswith("[") else inner)
        elif tag == "pub-id":
            kind = {"doi": "doi:", "pmid": "PMID: ", "pmcid": ""}.get(child.get("pub-id-type") or "", "")
            parts.append(f" {kind}{inner}")
        elif tag in ("related-article", "fn"):
            pass
        else:
            parts.append(inner)
        parts.append(child.tail or "")
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def table_md(wrap: ET.Element) -> list[str]:
    rows = []
    for tr in wrap.iter():
        if local(tr.tag) == "tr":
            cells = [text_of(c).replace("|", "\\|") for c in tr if local(c.tag) in ("td", "th")]
            rows.append(cells)
    if not rows:
        return ["[The source gives this table only as an image; its contents are not in this text.]"]
    width = max(len(r) for r in rows)
    out = []
    for i, r in enumerate(rows):
        out.append("| " + " | ".join(r + [""] * (width - len(r))) + " |")
        if i == 0:
            out.append("|" + "---|" * width)
    return out


def block(node: ET.Element, depth: int, out: list[str], dropped: list[str]) -> None:
    for child in node:
        tag = local(child.tag)
        if tag == "sec":
            title = child.find("./{*}title")
            heading = text_of(title) if title is not None else ""
            if heading and RETRACTION.search(heading):
                dropped.append(f"section '{heading}'")
                continue
            if heading:
                out += ["#" * min(depth + 1, 6) + " " + heading, ""]
            block(child, depth + 1, out, dropped)
        elif tag == "p":
            para = text_of(child)
            if RETRACTION.search(para):
                dropped.append(f"paragraph '{para[:60]}...'")
                continue
            if para:
                out += [para, ""]
        elif tag == "list":
            for item in child.iter():
                if local(item.tag) == "list-item":
                    out.append("- " + text_of(item))
            out.append("")
        elif tag in ("fig", "table-wrap"):
            label = child.find("./{*}label")
            caption = child.find("./{*}caption")
            name = text_of(label) if label is not None else ""
            words = " ".join(text_of(p) for p in caption.iter() if local(p.tag) in ("title", "p")) if caption is not None else ""
            out += [f"**{name}** {words}".strip(), ""]
            if tag == "table-wrap":
                out += table_md(child) + [""]
        elif tag in ("title", "label", "related-article", "notes", "fn-group"):
            continue
        else:
            block(child, depth, out, dropped)


def main() -> None:
    pmcid, out_path = sys.argv[1].upper().removeprefix("PMC"), Path(sys.argv[2])
    req = urllib.request.Request(EFETCH.format(pmcid), headers={"User-Agent": "manuscript-skills-benchmark"})
    with urllib.request.urlopen(req, timeout=90) as r:
        root = ET.fromstring(r.read())
    article = next(n for n in root.iter() if local(n.tag) == "article")
    dropped: list[str] = []
    title = next((text_of(n) for n in article.iter() if local(n.tag) == "article-title"), "")
    if RETRACTION.search(title):
        dropped.append(f"title prefix in '{title}'")
        title = re.sub(r"^\s*RETRACT\w*(?:\s+(?:ARTICLE|NOTICE))?\s*:\s*", "", title, flags=re.IGNORECASE)
    out = [f"# {title}", ""]
    abstract = next((n for n in article.iter() if local(n.tag) == "abstract"), None)
    if abstract is not None:
        out += ["## Abstract", ""]
        block(abstract, 2, out, dropped)
    body = next((n for n in article.iter() if local(n.tag) == "body"), None)
    if body is None:
        raise SystemExit("The record has no body: PubMed Central holds only a notice for this article.")
    block(body, 1, out, dropped)
    refs = [n for n in article.iter() if local(n.tag) == "ref"]
    if refs:
        out += ["## References", ""]
        for i, ref in enumerate(refs, 1):
            label = ref.find("./{*}label")
            # The citation may sit one level down (citation-alternatives), and a label may carry its own period.
            cite = next((c for c in ref.iter() if local(c.tag) in ("mixed-citation", "element-citation", "citation")), None)
            if cite is not None and local(cite.tag) == "element-citation":  # fields with no punctuation between them
                words = " ".join(s.strip() for s in cite.itertext() if s.strip())
            else:
                words = text_of(cite) if cite is not None else ""
            mark = text_of(label).rstrip(".") if label is not None else ""
            out.append(f"{mark}. {words}" if mark else f"- {words}")  # an unlabelled list stays unnumbered
    text = "\n".join(out).rstrip() + "\n"
    left = [m.group(0) for m in RETRACTION.finditer(text)]
    out_path.write_text(text, encoding="utf-8")
    print(f"{out_path}: {len(text.split())} words; left out: {dropped or 'nothing'}; 'retract' still in text: {len(left)}")


if __name__ == "__main__":
    main()
