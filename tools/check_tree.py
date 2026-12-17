#!/usr/bin/env python3
"""Validate tree/ against schema.md and report leaf and hour totals.

Usage:
    python tools/check_tree.py             # errors + summary, exit 1 on any error
    python tools/check_tree.py --markdown  # summary as a markdown table

Requires PyYAML (pip install pyyaml).
"""
import os
import re
import sys
from collections import defaultdict

try:
    import yaml
except ImportError:
    sys.exit("check_tree: PyYAML missing. Run: pip install pyyaml")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tree")

KINDS = {"domain", "branch", "leaf"}
TYPES = {"process", "theory"}
STATUSES = {"stub", "draft", "review", "merged"}
BANDS = {10, 20, 25, 30, 35, 40, 45}
EEE = {
    "eee:algebra-trig", "eee:calculus-1", "eee:calculus-2",
    "eee:differential-equations", "eee:linear-algebra", "eee:physics-1",
    "eee:physics-2", "eee:physics-3", "eee:chemistry-1", "eee:circuits-1",
    "eee:probability-stats", "eee:programming-python",
}
SEG = re.compile(r"^[a-z0-9][a-z0-9-]*$")
LEAF_REQ = ["id", "title", "kind", "parent", "type", "precedence", "weight",
            "est_hours", "prereqs", "scope", "status", "source_needed", "sources"]
BASE_REQ = ["id", "title", "kind", "parent"]
BODY_SECTIONS = ["## Claim", "## Mechanism", "## First principles",
                 "## Assumptions", "## Falsifier"]


def front_matter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    return yaml.safe_load(text[4:end]) or {}, text[end + 5:]


def path_id(rel):
    parts = rel.split(os.sep)
    name = parts[-1]
    if name in ("_domain.md", "_branch.md"):
        return ".".join(parts[:-1])
    return ".".join(parts[:-1] + [name[:-3]])


def main():
    as_md = "--markdown" in sys.argv
    errors = []
    nodes = {}
    bodies = {}

    for dirpath, _, files in os.walk(ROOT):
        for fn in sorted(files):
            if not fn.endswith(".md"):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT)
            fm, body = front_matter(full)
            if fm is None:
                errors.append(f"{rel}: missing or malformed front matter")
                continue
            nid = fm.get("id")
            expect = path_id(rel)
            if nid != expect:
                errors.append(f"{rel}: id '{nid}' != path id '{expect}'")
            for seg in expect.split("."):
                if not SEG.match(seg):
                    errors.append(f"{rel}: bad id segment '{seg}'")
            if expect in nodes:
                errors.append(f"{rel}: duplicate id '{expect}'")
            kind = fm.get("kind")
            if kind not in KINDS:
                errors.append(f"{rel}: kind '{kind}' not in {sorted(KINDS)}")
            want = {"domain": "_domain.md", "branch": "_branch.md"}.get(kind)
            if want and fn != want:
                errors.append(f"{rel}: kind {kind} must be in {want}")
            if kind == "leaf" and fn.startswith("_"):
                errors.append(f"{rel}: leaf file name must not start with '_'")
            req = LEAF_REQ if kind == "leaf" else BASE_REQ
            for k in req:
                if k not in fm:
                    errors.append(f"{rel}: missing field '{k}'")
            nodes[expect] = fm
            bodies[expect] = body

    for nid, fm in nodes.items():
        kind = fm.get("kind")
        parent = fm.get("parent")
        if kind == "domain":
            if parent is not None:
                errors.append(f"{nid}: domain parent must be null")
            continue
        if parent not in nodes:
            errors.append(f"{nid}: parent '{parent}' not found")
        elif nodes[parent].get("kind") == "leaf":
            errors.append(f"{nid}: parent '{parent}' is a leaf")
        elif parent != nid.rsplit(".", 1)[0]:
            errors.append(f"{nid}: parent '{parent}' != path parent")
        if kind != "leaf":
            continue
        if fm.get("type") not in TYPES:
            errors.append(f"{nid}: type '{fm.get('type')}' not in {sorted(TYPES)}")
        if fm.get("status") not in STATUSES:
            errors.append(f"{nid}: status '{fm.get('status')}' not in {sorted(STATUSES)}")
        if fm.get("precedence") not in BANDS:
            errors.append(f"{nid}: precedence '{fm.get('precedence')}' not in {sorted(BANDS)}")
        if fm.get("weight") not in (1, 2, 3):
            errors.append(f"{nid}: weight must be 1, 2 or 3")
        h = fm.get("est_hours")
        if not isinstance(h, int) or not 4 <= h <= 12:
            errors.append(f"{nid}: est_hours must be an integer 4-12")
        if not isinstance(fm.get("source_needed"), bool):
            errors.append(f"{nid}: source_needed must be true or false")
        srcs = fm.get("sources")
        if not isinstance(srcs, list):
            errors.append(f"{nid}: sources must be a list")
        status = fm.get("status")
        if status != "stub":
            missing = [s for s in BODY_SECTIONS if s not in bodies[nid]]
            if missing:
                errors.append(f"{nid}: status {status} but body lacks {missing}")
        if status == "merged":
            if fm.get("source_needed") is not False:
                errors.append(f"{nid}: merged with source_needed not false")
            if isinstance(srcs, list) and any(not s.get("verified") for s in srcs):
                errors.append(f"{nid}: merged with unverified sources")
        pre = fm.get("prereqs")
        if not isinstance(pre, list):
            errors.append(f"{nid}: prereqs must be a list")
            continue
        for p in pre:
            if isinstance(p, str) and p.startswith("eee:"):
                if p not in EEE:
                    errors.append(f"{nid}: unknown eee tag '{p}'")
                continue
            if p not in nodes:
                errors.append(f"{nid}: prereq '{p}' not found")
                continue
            if nodes[p].get("kind") != "leaf":
                errors.append(f"{nid}: prereq '{p}' is not a leaf")
                continue
            if p == nid:
                errors.append(f"{nid}: prereq on itself")
            pp, np_ = nodes[p].get("precedence"), fm.get("precedence")
            if isinstance(pp, int) and isinstance(np_, int) and pp > np_:
                errors.append(f"{nid}: prereq '{p}' band {pp} > node band {np_}")

    # cycle check over leaf prereqs
    graph = {n: [p for p in (fm.get("prereqs") or []) if p in nodes]
             for n, fm in nodes.items() if fm.get("kind") == "leaf"}
    state = {}

    def visit(n, stack):
        state[n] = 1
        for p in graph.get(n, []):
            if state.get(p) == 1:
                errors.append("prereq cycle: " + " -> ".join(stack + [n, p]))
            elif state.get(p) is None:
                visit(p, stack + [n])
        state[n] = 2

    for n in graph:
        if state.get(n) is None:
            visit(n, [])

    # summary
    leaves = defaultdict(int)
    hours = defaultdict(int)
    status_ct = defaultdict(int)
    band_ct = defaultdict(lambda: [0, 0])
    order = []
    for nid, fm in nodes.items():
        if fm.get("kind") == "domain":
            order.append((nid, fm.get("title", nid)))
        if fm.get("kind") != "leaf":
            continue
        dom = nid.split(".")[0]
        leaves[dom] += 1
        h = fm.get("est_hours") if isinstance(fm.get("est_hours"), int) else 0
        hours[dom] += h
        status_ct[fm.get("status")] += 1
        b = fm.get("precedence")
        band_ct[b][0] += 1
        band_ct[b][1] += h

    order.sort(key=lambda x: -leaves[x[0]])
    tl, th = sum(leaves.values()), sum(hours.values())

    if as_md:
        print("| Domain | Leaves | Est. hours |")
        print("|---|---|---|")
        for d, title in order:
            print(f"| {title} | {leaves[d]} | {hours[d]} |")
        print(f"| **Total** | **{tl}** | **{th}** |")
        print()
        print("| Band | Leaves | Est. hours |")
        print("|---|---|---|")
        for b in sorted(k for k in band_ct if isinstance(k, int)):
            print(f"| {b} | {band_ct[b][0]} | {band_ct[b][1]} |")
        print()
        print("Status: " + ", ".join(f"{k} {v}" for k, v in sorted(status_ct.items(), key=lambda x: str(x[0]))))
    else:
        for d, title in order:
            print(f"{d:<12} leaves {leaves[d]:>3}  hours {hours[d]:>4}")
        print(f"{'TOTAL':<12} leaves {tl:>3}  hours {th:>4}")
        print("bands: " + ", ".join(f"{b}:{band_ct[b][0]}/{band_ct[b][1]}h"
                                    for b in sorted(k for k in band_ct if isinstance(k, int))))
        print("status: " + ", ".join(f"{k}:{v}" for k, v in sorted(status_ct.items(), key=lambda x: str(x[0]))))

    if errors:
        print(f"\n{len(errors)} error(s):", file=sys.stderr)
        for e in errors:
            print("  " + e, file=sys.stderr)
        sys.exit(1)
    print("\nOK: no errors.")


if __name__ == "__main__":
    main()
