# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Check a paper's argument map (references/method.md) and draw it. EXPERIMENTAL.

    uv run --script argmap.py check MAP.yaml --paper PAPER.md [--json FLAGS.json] [--md FLAGS.md]
    uv run --script argmap.py tree MAP.yaml [--md TREE.md]
    uv run --script argmap.py graph MAP.yaml [--md GRAPH.md] [--html GRAPH.html]

`check` first refuses a map that is not the paper's (a quote the paper lacks, an unknown node, a link of an unknown
kind, a field outside its values), exit 2. Then it reads the map's structure only and lists what a referee would
ask about, each flag with the nodes it rests on:

- unsupported: a root claim with no path of `supports` down to the paper's own evidence;
- citation-only: a claim whose support is only citations or stated assumptions;
- discussion-only: a claim whose only own evidence is stated first in the Discussion;
- single-support: a root claim all of whose evidence passes through one node;
- unanswered-attack: something the paper says against a claim that it never answers;
- conflicting-quantity: one quantity given two values;
- causal-from-observation: a causal claim whose own evidence is all observational;
- comparison-one-sided: a comparative claim whose evidence never measured one of the groups it compares;
- general-from-one-system: a general claim whose evidence comes from one model, strain, dataset or cohort;
- stronger-than-support: a strongly worded claim whose supporting claims are all hedged;
- novel-without-search: a novelty claim supported by no citation;
- circular: a claim that supports itself through others;
- unlinked: evidence or a claim tied to nothing;
- shallow: most root claims rest straight on evidence, with no Results claim between (the paper leaps from data to
  conclusion, or the map skipped its steps: check which);
- uneven: one root claim holds most of the evidence while others rest on one leaf or none.

The shape (each root's depth, its evidence, the median depth) is printed with the flags. `graph` draws the map as a
Mermaid diagram, in Markdown or a self-contained HTML page (claims as boxes, evidence as rounded boxes, citations
and assumptions as their own shapes; attacks red, qualifiers dashed; flagged nodes outlined).

Exit 0 checked (flags or none), 2 the map is refused.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

import yaml

KINDS = {"claim", "evidence", "citation", "assumption"}
TYPES = {"causal", "comparative", "general", "novel", "descriptive"}
STRENGTHS = {"strong", "plain", "hedged"}
DESIGNS = {"intervention", "observation"}
LINKS = {"supports", "attacks", "qualifies"}
LATE = re.compile(r"discussion|conclusion", re.IGNORECASE)


def norm(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[*_`]|\^|\[|\]", "", text)
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return " ".join(text.split()).lower()


def refusals(doc: dict, paper: str) -> list[str]:
    out: list[str] = []
    nodes = doc.get("nodes") or []
    ids = [n.get("id") for n in nodes]
    if len(ids) != len(set(ids)):
        out.append("Two nodes share an id.")
    text = norm(paper)
    for n in nodes:
        nid = n.get("id")
        if n.get("kind") not in KINDS:
            out.append(f"{nid}: kind must be one of {sorted(KINDS)}.")
        if not n.get("quote") or norm(str(n["quote"])) not in text:
            out.append(f"{nid}: the quote is not in the paper: {str(n.get('quote'))[:80]!r}")
        for field, allowed in (("type", TYPES), ("strength", STRENGTHS), ("design", DESIGNS)):
            if n.get(field) is not None and n[field] not in allowed:
                out.append(f"{nid}: {field} must be one of {sorted(allowed)}.")
    known = set(ids)
    for i, link in enumerate(doc.get("links") or [], 1):
        if link.get("type") not in LINKS:
            out.append(f"link {i}: type must be one of {sorted(LINKS)}.")
        for end in ("from", "to"):
            if link.get(end) not in known:
                out.append(f"link {i}: {end} names no node ({link.get(end)}).")
        for other in link.get("answered_by") or []:
            if other not in known:
                out.append(f"link {i}: answered_by names no node ({other}).")
    return out


def check(doc: dict) -> list[dict]:
    nodes = {n["id"]: n for n in doc.get("nodes") or []}
    links = doc.get("links") or []
    supporters: dict[str, list[str]] = defaultdict(list)
    for link in links:
        if link["type"] == "supports":
            supporters[link["to"]].append(link["from"])
    flags: list[dict] = []

    def flag(kind: str, nodes_: list[str], why: str) -> None:
        flags.append({"kind": kind, "nodes": nodes_, "why": why})

    def leaves(nid: str, seen: frozenset = frozenset()) -> set[str]:
        """The nodes without supporters of their own reached from nid by supports."""
        if nid in seen:
            return set()
        below = supporters.get(nid, [])
        if not below:
            return {nid}
        out: set[str] = set()
        for b in below:
            out |= leaves(b, seen | {nid})
        return out

    def paths(nid: str, seen: tuple = ()) -> list[tuple[str, ...]]:
        if nid in seen:
            return []
        below = supporters.get(nid, [])
        if not below:
            return [(nid,)]
        return [(nid, *p) for b in below for p in paths(b, seen + (nid,))]

    def own_evidence(nid: str) -> list[str]:
        return sorted(x for x in leaves(nid) if x != nid and nodes[x]["kind"] == "evidence")

    # circular
    def cycle(nid: str, stack: tuple) -> tuple | None:
        if nid in stack:
            return stack[stack.index(nid):] + (nid,)
        for b in supporters.get(nid, []):
            found = cycle(b, stack + (nid,))
            if found:
                return found
        return None
    seen_cycles: set[frozenset] = set()
    for nid in nodes:
        c = cycle(nid, ())
        if c and frozenset(c) not in seen_cycles:
            seen_cycles.add(frozenset(c))
            flag("circular", list(c), "These claims support each other in a ring; none rests on evidence outside it.")

    for nid, n in nodes.items():
        if n["kind"] != "claim":
            continue
        below = leaves(nid) - {nid}
        evidence = own_evidence(nid)
        if n.get("root") and not evidence:
            flag("unsupported", [nid], "No path of support leads from this root claim to the paper's own evidence.")
        elif below and all(nodes[x]["kind"] in ("citation", "assumption") for x in below):
            flag("citation-only", [nid, *sorted(below)],
                 "Everything under this claim is other work or a stated assumption; the paper shows none of it.")
        if evidence and all(LATE.search(nodes[x].get("section") or "") for x in evidence):
            flag("discussion-only", [nid, *evidence], "The only evidence for this claim is first stated in the Discussion.")
        if n.get("root") and len(evidence) >= 1:
            routes = [p for p in paths(nid) if nodes[p[-1]]["kind"] == "evidence"]
            common = set(routes[0][1:]) if routes else set()
            for p in routes[1:]:
                common &= set(p[1:])
            if common:
                key = sorted(common, key=lambda x: routes[0].index(x))[0]
                flag("single-support", [nid, key],
                     f"Every line of evidence for this root claim passes through {key}; if it falls, the claim has none.")
        if n.get("type") == "causal" and evidence and all(nodes[x].get("design") == "observation" for x in evidence):
            flag("causal-from-observation", [nid, *evidence],
                 "A causal claim whose evidence all observes, and none manipulates, the factor it names.")
        if n.get("type") == "comparative" and n.get("compares") and evidence:
            measured = {norm(a) for x in evidence for a in nodes[x].get("about") or []}
            missing = [g for g in n["compares"] if norm(g) not in measured]
            if missing:
                flag("comparison-one-sided", [nid, *evidence],
                     f"The claim compares {', '.join(n['compares'])}, but no evidence under it measured "
                     f"{', '.join(missing)}.")
        if n.get("type") == "general" and evidence:
            systems = {norm(nodes[x]["system"]) for x in evidence if nodes[x].get("system")}
            if len(systems) <= 1:
                flag("general-from-one-system", [nid, *evidence],
                     f"A general claim whose evidence comes from one system ({', '.join(systems) or 'unnamed'}).")
        if n.get("strength") == "strong":
            claims_below = [b for b in supporters.get(nid, []) if nodes[b]["kind"] == "claim"]
            if claims_below and all(nodes[b].get("strength") == "hedged" for b in claims_below):
                flag("stronger-than-support", [nid, *claims_below],
                     "Strongly worded, while every claim supporting it is hedged.")
        if n.get("type") == "novel" and not any(nodes[x]["kind"] == "citation" for x in leaves(nid)):
            flag("novel-without-search", [nid], "A novelty claim with no citation of the closest prior work under it.")

    for link in links:
        if link["type"] == "attacks" and not link.get("answered_by"):
            flag("unanswered-attack", [link["from"], link["to"]],
                 "The paper states this against the claim and does not answer it.")

    values: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for nid, n in nodes.items():
        q = n.get("quantity")
        if q and q.get("name") is not None:
            values[norm(str(q["name"]))][f"{q.get('value')} {q.get('unit') or ''}".strip()].append(nid)
    for name, by_value in values.items():
        if len(by_value) > 1:
            flag("conflicting-quantity", sorted(x for v in by_value.values() for x in v),
                 f"'{name}' is given as " + " and as ".join(f"{v} ({', '.join(ids)})" for v, ids in by_value.items()) + ".")

    shape = shape_of(nodes, supporters)
    roots = shape["roots"]
    if len(roots) >= 2:
        flat = [r for r in roots if r["depth"] <= 1]
        if len(flat) * 2 > len(roots):
            flag("shallow", [r["id"] for r in flat],
                 f"{len(flat)} of {len(roots)} root claims rest straight on evidence, with no Results claim between.")
        counts = sorted((r["evidence"] for r in roots), reverse=True)
        total = sum(counts)
        if total >= 4 and counts[0] * 3 >= total * 2 and sum(1 for c in counts if c <= 1) >= 1:
            heavy = [r["id"] for r in roots if r["evidence"] == counts[0]]
            thin = [r["id"] for r in roots if r["evidence"] <= 1]
            flag("uneven", heavy + thin,
                 f"{', '.join(heavy)} holds {counts[0]} of {total} pieces of evidence; {', '.join(thin)} rest on one or none.")

    linked = {link["from"] for link in links} | {link["to"] for link in links}
    for nid, n in nodes.items():
        if nid not in linked and not n.get("root"):
            flag("unlinked", [nid], "The paper states this but the map ties it to no claim.")
    return flags


def shape_of(nodes: dict, supporters: dict) -> dict:
    """Each root claim's depth (the longest chain of supports down to the paper's evidence) and its evidence count."""
    def depth(nid: str, seen: frozenset = frozenset()) -> int:
        below = [b for b in supporters.get(nid, []) if b not in seen]
        return 0 if not below else 1 + max(depth(b, seen | {nid}) for b in below)

    def evidence(nid: str, seen: frozenset = frozenset()) -> set[str]:
        out = {nid} if nodes[nid]["kind"] == "evidence" else set()
        for b in supporters.get(nid, []):
            if b not in seen:
                out |= evidence(b, seen | {nid})
        return out

    roots = [{"id": nid, "depth": depth(nid), "evidence": len(evidence(nid) - {nid})}
             for nid, n in nodes.items() if n.get("root")]
    depths = sorted(r["depth"] for r in roots)
    return {"roots": roots, "median_depth": depths[len(depths) // 2] if depths else 0,
            "max_depth": max(depths, default=0)}


def flags_markdown(flags: list[dict], doc: dict) -> str:
    nodes = {n["id"]: n for n in doc.get("nodes") or []}
    supporters: dict[str, list[str]] = defaultdict(list)
    for link in doc.get("links") or []:
        if link["type"] == "supports":
            supporters[link["to"]].append(link["from"])
    shape = shape_of(nodes, supporters)
    lines = ["# The argument map's flags (experimental)", "",
             f"{len(nodes)} nodes, {len(doc.get('links') or [])} links, {len(flags)} flags. Root claims: "
             f"{len(shape['roots'])}; median depth {shape['median_depth']}, deepest {shape['max_depth']}.", "",
             "| Root | Depth | Evidence |", "|---|---|---|",
             *[f"| {r['id']} | {r['depth']} | {r['evidence']} |" for r in shape["roots"]], ""]
    by: dict[str, list[dict]] = defaultdict(list)
    for f in flags:
        by[f["kind"]].append(f)
    for kind, group in by.items():
        lines += [f"## {kind} ({len(group)})", ""]
        for f in group:
            lines.append(f"- {f['why']}")
            for nid in f["nodes"][:4]:
                n = nodes[nid]
                lines.append(f"  - {nid} ({n.get('section', '?')}): \"{str(n['quote'])[:160]}\"")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def tree_markdown(doc: dict) -> str:
    nodes = {n["id"]: n for n in doc.get("nodes") or []}
    under: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for link in doc.get("links") or []:
        under[link["to"]].append((link["type"], link["from"]))
    mark = {"supports": "+", "attacks": "-", "qualifies": "~"}
    lines = ["# Argument map (experimental)", "", "`+` supports, `-` attacks, `~` qualifies.", ""]

    def walk(nid: str, depth: int, how: str, seen: frozenset) -> None:
        n = nodes[nid]
        tag = "/".join(x for x in (n["kind"], n.get("type"), n.get("strength")) if x)
        lines.append(f"{'  ' * depth}- {how}{nid} [{tag}] {n.get('text') or n['quote']}")
        if nid in seen:
            return
        for kind, child in under.get(nid, []):
            walk(child, depth + 1, f"{mark[kind]} ", seen | {nid})

    for nid, n in nodes.items():
        if n.get("root"):
            walk(nid, 0, "", frozenset())
    return "\n".join(lines) + "\n"


SHAPES = {"claim": ('["', '"]'), "evidence": ('("', '")'), "citation": ('[["', '"]]'), "assumption": ('{{"', '"}}')}


def mermaid(doc: dict, flagged: set[str]) -> str:
    nodes = {n["id"]: n for n in doc.get("nodes") or []}
    out = ["flowchart BT"]
    for nid, n in nodes.items():
        label = f"{nid}: {n.get('text') or n['quote']}"
        label = re.sub(r'["<>{}\[\]|#]', "'", label)[:90]
        left, right = SHAPES[n["kind"]]
        out.append(f"  {nid}{left}{label}{right}")
    styles = []
    for i, link in enumerate(doc.get("links") or []):
        arrow = {"supports": "-->", "attacks": "-->", "qualifies": "-.->"}[link["type"]]
        out.append(f"  {link['from']} {arrow} {link['to']}")
        if link["type"] == "attacks":
            styles.append(f"  linkStyle {i} stroke:#c0392b,stroke-width:2px")
    out += styles
    out.append("  classDef root stroke-width:3px")
    out.append("  classDef flagged stroke:#d35400,stroke-dasharray:4 2")
    roots = [nid for nid, n in nodes.items() if n.get("root")]
    if roots:
        out.append(f"  class {','.join(roots)} root")
    if flagged & set(nodes):
        out.append(f"  class {','.join(sorted(flagged & set(nodes)))} flagged")
    return "\n".join(out) + "\n"


def graph_html(diagram: str, title: str) -> str:
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title>"
            "<style>body{font-family:sans-serif;margin:16px;background:#fff}</style></head><body>"
            f"<h1>{title}</h1><p>Boxes are claims, rounded boxes evidence, double boxes citations, diamonds "
            "assumptions; arrows point to what they support, red ones attack, dashed ones qualify; thick borders "
            "are root claims, dashed orange ones carry a flag.</p>"
            f"<pre class='mermaid'>{diagram}</pre>"
            "<script type='module'>import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.esm.min.mjs';"
            "mermaid.initialize({startOnLoad:true,flowchart:{useMaxWidth:false}});</script></body></html>\n")


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    c = sub.add_parser("check")
    c.add_argument("map", type=Path)
    c.add_argument("--paper", type=Path, required=True)
    c.add_argument("--json", type=Path)
    c.add_argument("--md", type=Path)
    t = sub.add_parser("tree")
    t.add_argument("map", type=Path)
    t.add_argument("--md", type=Path)
    g = sub.add_parser("graph")
    g.add_argument("map", type=Path)
    g.add_argument("--md", type=Path)
    g.add_argument("--html", type=Path)
    args = ap.parse_args(argv)
    doc = yaml.safe_load(args.map.read_text(encoding="utf-8")) or {}
    if args.command == "graph":
        flagged = {x for f in check(doc) for x in f["nodes"]}
        diagram = mermaid(doc, flagged)
        if args.html:
            args.html.write_text(graph_html(diagram, f"Argument map: {doc.get('paper', '')}"), encoding="utf-8")
        md = "```mermaid\n" + diagram + "```\n"
        (args.md.write_text(md, encoding="utf-8") if args.md else print(md if not args.html else ""))
        return 0
    if args.command == "tree":
        out = tree_markdown(doc)
        (args.md.write_text(out, encoding="utf-8") if args.md else print(out))
        return 0
    if problems := refusals(doc, args.paper.read_text(encoding="utf-8")):
        print("\n".join(problems))
        return 2
    flags = check(doc)
    if args.json:
        args.json.write_text(json.dumps({"flags": flags}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md = flags_markdown(flags, doc)
    (args.md.write_text(md, encoding="utf-8") if args.md else print(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
