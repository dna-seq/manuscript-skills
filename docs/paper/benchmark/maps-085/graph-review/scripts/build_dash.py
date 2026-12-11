"""Build an Argument-map dashboard for each benchmark map, as tests/test_argmap.py does."""
import sys, json, shutil, importlib.util
from pathlib import Path
WT = Path(sys.argv[1]); OUT = Path(sys.argv[2])
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m; spec.loader.exec_module(m); return m
argmap = load("argmap", WT / "skills/manuscript-argument-map/scripts/argmap.py")
collect = load("collect", WT / "skills/manuscript-dashboard/scripts/collect.py")
viz = sys.modules["dashboard"]
for p in sys.argv[3:]:
    src = WT / "docs/paper/benchmark/maps-085" / p
    work = OUT / p; shutil.rmtree(work, ignore_errors=True); work.mkdir(parents=True)
    paper = work / "paper.md"; shutil.copy(src / "paper.md", paper)
    run = work / "RUN"
    assert argmap.main(["findings", str(src / "argument.yaml"), "--paper", str(paper), "--run", str(run)]) == 0
    stage = json.loads((run / "manuscript-argument-map" / "findings.json").read_text())
    findings = [{**{k: f[k] for k in ("id", "category", "section", "summary", "severity", "stage", "quote", "detail",
                                       "action", "decision") if f.get(k) is not None},
                 "assessment": "candidate", "resolution": "open", "skills": ["manuscript-argument-map"],
                 "sources": [{"skill": "manuscript-argument-map", "id": f["id"]}],
                 "evidence": [{"path": f"manuscript-argument-map/{e['path']}", "quote": e["quote"]} for e in f["evidence"]]}
                for f in stage["findings"]]
    inv = {"schema_version": 2, "title": f"Benchmark {p}", "run_id": f"maps-{p}", "scope": "The argument map.",
           "coverage": [{"skill": "manuscript-argument-map", "status": "completed", "note": "The whole paper.",
                         "evidence": findings[0]["evidence"]}],
           "findings": findings, "changes": [], "argument_map": collect.argument_map(run)}
    collect.link_argument_map(inv)
    (run / "inventory.json").write_text(json.dumps(inv))
    viz.render(run / "inventory.json", work / "out")
    print(p, next((work / "out").glob("*.html")))
