# /// script
# requires-python = ">=3.11"
# dependencies = ["httpx", "pyyaml"]
# ///
"""Find papers whose referees rejected the first version and that were widely used afterwards.

    resisted.py screen --cache DIR --out resisted.yaml  # asks OpenAlex and F1000Research
    resisted.py draw resisted.yaml --out resisted-draw.yaml

The rule, fixed before any paper was looked at (resisted.md):
- Pool: F1000Research papers of 2013 to 2021 in the life and health sciences or computer science, that report research
  or a tool (KINDS). The journal prints every version, each referee's report on it and the referee's verdict.
- Resisted: at least one referee gave version 1 "not approved" (`reject` in the journal's XML).
- Useful: among the 10 % most cited works of its field, type and year (OpenAlex).
- Little used, the comparison: rejected in the same way, cited less than the median of its field, type and year.
- The draw: PAIRS useful papers by a seeded shuffle, each with a little-used one of the same kind and nearest year.
"""

from __future__ import annotations

import argparse
import random
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import httpx
import yaml

OPENALEX = "https://api.openalex.org/works"
SOURCE = "S4210239046"
YEARS = "2013-2021"
FIELDS = "primary_topic.domain.id:1|4,"  # Life Sciences, Health Sciences
COMPUTING = "primary_topic.field.id:17,"  # Computer Science
KINDS = ("research article", "research note", "software tool article", "method article", "clinical trial",
         "observation article", "data note", "study protocol")
PAIRS = 5
SEED = 20261226
SAMPLE = 600


def works(client: httpx.Client, where: str, sample: int | None = None) -> list[dict]:
    """Every work the filter gives, or a seeded sample of them."""
    found: dict[str, dict] = {}
    for scope in (FIELDS, COMPUTING):
        page = 1
        while True:
            params = {"filter": f"{scope}primary_location.source.id:{SOURCE},publication_year:{YEARS},{where}",
                      "per-page": 200, "page": page,
                      "select": "doi,title,publication_year,cited_by_count,citation_normalized_percentile,primary_topic"}
            if sample:
                params |= {"sample": sample, "seed": SEED}
            answer = client.get(OPENALEX, params=params)
            answer.raise_for_status()
            rows = answer.json()["results"]
            found |= {row["doi"]: row for row in rows if row["doi"]}
            if len(rows) < 200:
                break
            page += 1
    return list(found.values())


def verdicts(xml: bytes) -> tuple[str, list[str]]:
    """The paper's kind and each referee's verdict on this version."""
    root = ET.fromstring(xml)
    kind = next((s.text or "" for s in root.iterfind("./front//subj-group//subject")), "")
    given = []
    for report in root.iter("sub-article"):
        if report.get("article-type") != "reviewer-report":
            continue
        for meta in report.iter("custom-meta"):
            if (meta.findtext("meta-name") or "").strip() == "recommendation":
                given.append((meta.findtext("meta-value") or "").strip())
    return kind.strip(), given


def first_version(client: httpx.Client, row: dict, cache: Path) -> dict:
    stem = re.sub(r"\.\d+$", "", row["doi"].removeprefix("https://doi.org/"))
    record = {"doi": f"{stem}.1", "title": row["title"], "year": row["publication_year"],
              "cited_by": row["cited_by_count"],
              "percentile": round((row["citation_normalized_percentile"] or {}).get("value") or 0, 4),
              "field": row["primary_topic"]["field"]["display_name"]}
    kept = cache / (record["doi"].rsplit("/", 1)[1] + ".xml")
    try:
        if not kept.is_file():
            answer = client.get("https://f1000research.com/extapi/article/xml", params={"doi": record["doi"]})
            answer.raise_for_status()
            ET.fromstring(answer.content)
            kept.write_bytes(answer.content)
        record["kind"], record["verdicts"] = verdicts(kept.read_bytes())
    except httpx.HTTPStatusError as error:
        record["error"] = f"HTTP {error.response.status_code}"
    except (httpx.HTTPError, ET.ParseError) as error:
        record["error"] = type(error).__name__
    return record


def screen(args: argparse.Namespace) -> int:
    args.cache.mkdir(parents=True, exist_ok=True)
    with httpx.Client(timeout=40, follow_redirects=True) as client:
        useful = works(client, "citation_normalized_percentile.is_in_top_10_percent:true")
        rest = [w for w in works(client, "citation_normalized_percentile.is_in_top_10_percent:false", SAMPLE)
                if ((w["citation_normalized_percentile"] or {}).get("value") or 0) < 0.5]
        out: dict = {"searched": date.today().isoformat(), "groups": {}}
        with ThreadPoolExecutor(3) as pool:  # more at once and the journal leaves requests unanswered
            asked = {name: [pool.submit(first_version, client, row, args.cache) for row in rows]
                     for name, rows in (("useful", useful), ("little_used", rest))}
            answers = {name: [job.result() for job in jobs] for name, jobs in asked.items()}
    for name, read in answers.items():
        right = [r for r in read if r.get("kind", "").lower() in KINDS]
        rejected = [r for r in right if "reject" in r["verdicts"]]
        out["groups"][name] = {
            "asked": len(read), "unread": dict(Counter(r["error"] for r in read if "error" in r)), "right_kind": len(right),
            "with_verdicts": sum(bool(r["verdicts"]) for r in right), "rejected": len(rejected),
            "papers": sorted(({k: v for k, v in r.items() if k != "error"} for r in rejected), key=lambda r: r["doi"])}
        print(name, {k: v for k, v in out["groups"][name].items() if k != "papers"})
    args.out.write_text(yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
    return 0


def draw(args: argparse.Namespace) -> int:
    groups = yaml.safe_load(args.screened.read_text(encoding="utf-8"))["groups"]
    useful, rest = groups["useful"]["papers"], list(groups["little_used"]["papers"])
    random.Random(SEED).shuffle(useful)
    pairs = []
    for paper in useful:
        same = [r for r in rest if r["kind"].lower() == paper["kind"].lower()]
        if len(pairs) == PAIRS or not same:
            continue
        match = min(same, key=lambda r: (abs(r["year"] - paper["year"]), r["doi"]))
        rest.remove(match)
        pairs.append({"useful": paper, "little_used": match})
    args.out.write_text(yaml.safe_dump({"seed": SEED, "pairs": pairs}, sort_keys=False, allow_unicode=True, width=120),
                        encoding="utf-8")
    for pair in pairs:
        for name, r in pair.items():
            print(f"{name:12} {r['year']} {r['kind']}: {r['title']} ({r['cited_by']} citations; {', '.join(r['verdicts'])})")
    return 0 if len(pairs) == PAIRS else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("screen")
    one.add_argument("--out", type=Path, required=True)
    one.add_argument("--cache", type=Path, required=True, help="each paper read, kept; run again to ask for the unread")
    one.set_defaults(run=screen)
    two = commands.add_parser("draw")
    two.add_argument("screened", type=Path)
    two.add_argument("--out", type=Path, required=True)
    two.set_defaults(run=draw)
    args = parser.parse_args()
    return args.run(args)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    raise SystemExit(main())
