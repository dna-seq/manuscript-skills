"""Render argument-map graphs to PNG with headless Chromium and measure node overlaps and edge crossings."""
import json, sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright

METRICS = r"""
(sel) => {
  const svg = document.querySelector(sel.svg);
  if (!svg) return null;
  const boxes = [...svg.querySelectorAll(sel.node)].map(g => { const r = g.getBoundingClientRect(); return {x: r.left, y: r.top, w: r.width, h: r.height}; });
  const paths = [...svg.querySelectorAll(sel.edge)].map(p => {
    const n = 24, L = p.getTotalLength(), m = p.getScreenCTM(), pts = [];
    for (let i = 0; i <= n; i++) { const q = p.getPointAtLength(L * i / n); pts.push({x: m.a*q.x + m.c*q.y + m.e, y: m.b*q.x + m.d*q.y + m.f}); }
    return pts;
  });
  let overlaps = 0;
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i], b = boxes[j];
    if (a.x < b.x + b.w - 1 && b.x < a.x + a.w - 1 && a.y < b.y + b.h - 1 && b.y < a.y + a.h - 1) overlaps++;
  }
  const cross = (p1, p2, p3, p4) => {
    const d = (a, b, c) => (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x);
    const d1 = d(p3, p4, p1), d2 = d(p3, p4, p2), d3 = d(p1, p2, p3), d4 = d(p1, p2, p4);
    return ((d1 > 0) !== (d2 > 0)) && ((d3 > 0) !== (d4 > 0)) && d1 && d2 && d3 && d4;
  };
  const near = (a, b) => Math.hypot(a.x - b.x, a.y - b.y) < 6;
  let crossings = 0;
  for (let i = 0; i < paths.length; i++) for (let j = i + 1; j < paths.length; j++) {
    const A = paths[i], B = paths[j];
    if (near(A[0], B[0]) || near(A.at(-1), B.at(-1)) || near(A[0], B.at(-1)) || near(A.at(-1), B[0])) continue; // shared end
    let hit = false;
    for (let a = 0; a < A.length - 1 && !hit; a++) for (let b = 0; b < B.length - 1 && !hit; b++) if (cross(A[a], A[a+1], B[b], B[b+1])) hit = true;
    if (hit) crossings++;
  }
  let through = 0;  // an edge passing through a node box that is not its own end
  for (const P of paths) for (const b of boxes) {
    const inside = q => q.x > b.x + 2 && q.x < b.x + b.w - 2 && q.y > b.y + 2 && q.y < b.y + b.h - 2;
    if (inside(P[0]) || inside(P.at(-1))) continue;
    if (P.slice(1, -1).some(inside)) through++;
  }
  const r = svg.getBoundingClientRect();
  return {nodes: boxes.length, edges: paths.length, overlaps, crossings, through, width: Math.round(r.width), height: Math.round(r.height)};
}
"""

def main(out: Path, jobs: list[str]):
    proxy = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
    results = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(proxy={"server": proxy, "bypass": "localhost,127.0.0.1"} if proxy else None)
        for job in jobs:
            kind, name, path = job.split(":", 2)
            page = browser.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=1)
            page.goto(Path(path).resolve().as_uri())
            if kind == "perroot":
                page.wait_for_selector("pre.mermaid svg g.node", timeout=90000); page.wait_for_timeout(3000)
                n = page.locator("pre.mermaid").count(); parts = []
                for i in range(n):
                    page.evaluate("(i) => document.querySelectorAll('pre.mermaid').forEach((p, j) => p.querySelector('svg') && p.querySelector('svg').classList.toggle('cur', j === i))", i)
                    parts.append(page.evaluate(METRICS, {"svg": "svg.cur", "node": "g.node", "edge": "path.flowchart-link, g.edgePaths path"}))
                results[f"{name}-perroot"] = parts
                page.screenshot(path=str(out / f"{name}-perroot.png"), full_page=True)
            elif kind == "mermaid":
                page.wait_for_selector("pre.mermaid svg g.node", timeout=90000); page.wait_for_timeout(1500)
                sel = {"svg": "pre.mermaid svg", "node": "g.node", "edge": "path.flowchart-link, g.edgePaths path"}
                m = page.evaluate(METRICS, sel)
                page.screenshot(path=str(out / f"{name}-mermaid.png"), full_page=True)
                results[f"{name}-mermaid"] = m
            else:
                page.get_by_text("Argument map", exact=True).first.click()
                page.wait_for_selector("svg.am-svg"); page.wait_for_timeout(600)
                sel = {"svg": "svg.am-svg", "node": "g.am-node", "edge": "path.am-link"}
                def full_shot(fname):
                    full = page.evaluate("() => { const s = document.querySelector('svg.am-svg'); const c = s.cloneNode(true); const d = document.createElement('div'); d.id = 'am-full'; d.className = 'am-graph'; d.style.cssText = 'position:absolute;left:0;top:0;z-index:9999;overflow:visible;max-height:none;width:max-content'; d.append(c); document.body.append(d); return [s.getBoundingClientRect().width, s.getBoundingClientRect().height]; }")
                    page.set_viewport_size({"width": int(full[0]) + 20, "height": max(900, int(full[1]) + 20)})
                    page.locator("#am-full").screenshot(path=str(out / fname))
                    page.evaluate("() => document.getElementById('am-full').remove()")
                    page.set_viewport_size({"width": 1400, "height": 900})
                page.set_viewport_size({"width": 1400, "height": 1150}); page.wait_for_timeout(300); page.screenshot(path=str(out / f"{name}-tab.png"))
                for scope in (("whole",) if kind == "old" else ("default", "whole")):
                    if scope == "whole" and kind != "old":
                        page.get_by_role("button", name="Whole map").click(); page.wait_for_timeout(200)
                    results[f"{name}-{scope}"] = page.evaluate(METRICS, sel)
                    full_shot(f"{name}-{scope}.png")
                cl = page.locator("g.am-cluster")
                if cl.count():
                    cl.first.click(); page.wait_for_timeout(200)
                    results[f"{name}-whole-unfolded"] = page.evaluate(METRICS, sel)
                flagged = page.locator("g.am-node.am-flagged:not(.am-cluster)")
                if flagged.count():
                    flagged.first.click(); page.wait_for_timeout(300)
                    page.screenshot(path=str(out / f"{name}-tab-node.png"), full_page=True)
            page.close()
        browser.close()
    print(json.dumps(results, indent=1))
    (out / ("metrics-" + jobs[0].split(":")[0] + ".json")).write_text(json.dumps(results, indent=1))

if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2:])
