## What this PR does

- Type: node | assessment | sources | docs | rules
- Node(s) / files:
- Summary (≤3 lines):

## Redline checklist

**Node PRs:**

- [ ] `python tools/check_tree.py` passes (QUINN posted output)
- [ ] SAL verdict: BLOCK / REVISE / PASS (round __); all items RESOLVED
- [ ] Author revision addresses every SAL item, with item labels cited
- [ ] ELI: PASS (units, recomputation, prereqs, EMPIRICAL-ONLY tags)
- [ ] CITA: no `NO`; no claim resting on C-grade sources only; `CANNOT-VERIFY` items cleared or reworded
- [ ] `status: merged` and `source_needed: false` set in the final commit
- [ ] No quoted standard text; no employer content

**Assessment PRs:**

- [ ] Items carry `nodes: [...]`, and every node listed is merged
- [ ] ELI blind solve posted **before** the solutions file was committed
- [ ] Match table posted; no open `blocked:mismatch`
- [ ] Recall ≤ 20% of points; at least one falsifier item per exam

**All PRs:**

- [ ] Writes only to paths the author or bot owns (AGENTS.md)
- [ ] Open PRs repo-wide ≤ 5
- [ ] Human sign-off: ____
