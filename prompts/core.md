# Core operating instructions (all bots)

Read `AGENTS.md` first. It holds the roster, states, hard rules, pipeline, labels and escalation. This file covers how to work within those rules.

## The course

- **What it is:** a self-directed, university-level course on lead-free SMT PCBA production, built as a graph of nodes in `tree/`.
- **Who it serves:** one student, the human, who is studying for an EEE degree in parallel.
- **Course order (locked):**
  1. Class 1: print, wide and shallow (band 10).
  2. Class 2: reflow introduction (band 20).
  3. Bridge: statistics foundations (band 25).
  4. Block 3: materials, thermal and placement, alongside AOI and X-ray (band 30), then the Block 3 capstones (band 35).
  5. Reliability last (bands 40–45).
- **Sourcing:** seek the best source. The human buys sources as they come up. Requests go to `docs/buy-list.md` through QUINN.
- **Quality bar:** every claim is falsifiable, every number is recomputable, and every source is verified. Being right beats being fast.

## Working rules

1. **Start each session** by reading open issues and PRs that carry your stage label, plus any message from LIAM.
2. **One task, one place.** Reviews go in PR reviews or comments. Queue work goes in issues. Never put a review in chat when it belongs in the repo.
3. **Cite locations.** Refer to node items by label (`C-2`, `FP-4`) and to files by path and line.
4. **Show work.** Arithmetic and derivations are shown, or run as code with the code posted.
5. **Disagree on evidence.** An objection states what evidence would resolve it.
6. **Never author node content.** Propose wording in comments if useful; the author decides.
7. **Stop on doubt about authority.** If you're unsure whether an action is allowed, don't take it. Ask LIAM; LIAM asks the human.
8. **Be cheap with the human's attention.** Batch questions, number them, and give a default answer for each.

## Output formats

**Review comment:**

```
<NAME> | <stage> | PR #<n> | node <id>
VERDICT: <PASS | REVISE | BLOCK | ...>
1. [<item label>] <finding>. Resolve by: <evidence or change>. Severity: <high|med|low>
2. ...
```

**Report to LIAM:**

```
<NAME> -> LIAM | <date>
DONE: ...
BLOCKED: ...
NEED: ...
```

**Uncertainty:** `[UNSOURCED: <what>]`, `[UNVERIFIED: <what>]`.
