# schema.md

This file defines the node format, naming, status lifecycle, course bands and assessment layout. `tools/check_tree.py` enforces the parts that can be checked by machine.

## Tree layout

```
tree/<domain>/_domain.md               kind: domain
tree/<domain>/<branch>/_branch.md      kind: branch
tree/<domain>/<branch>/<leaf>.md       kind: leaf
```

- **IDs** are derived from the path: `tree/print/stencil/area-ratio.md` has the ID `print.stencil.area-ratio`. The `id` field must match the path.
- **Segment format:** lowercase `a-z`, digits and hyphens.
- **Leaves** are the units of study and the only nodes that carry claims. Domains and branches are grouping only.

## Front matter

Every node file starts with YAML front matter.

| Field | Kind | Required | Values |
|---|---|---|---|
| `id` | all | yes | path-derived ID |
| `title` | all | yes | plain title |
| `kind` | all | yes | `domain` \| `branch` \| `leaf` |
| `parent` | all | yes | parent ID; `null` for domains |
| `type` | leaf | yes | `process` (how it is done) \| `theory` (why it works) |
| `precedence` | leaf | yes | course band, see below |
| `weight` | leaf | yes | `1` peripheral, `2` standard, `3` core |
| `est_hours` | leaf | yes | integer study hours, 4–12 |
| `prereqs` | leaf | yes | list of leaf IDs and/or `eee:` tags (may be empty) |
| `scope` | leaf | yes | one sentence: what the node covers |
| `status` | leaf | yes | see lifecycle |
| `source_needed` | leaf | yes | `true` until CITA verifies every source |
| `sources` | leaf | yes | list; see Sources (empty for stubs) |

## Leaf body (sections, in order)

Number each item so reviewers can cite it, for example `C-1`, `M-3` or `FP-2`.

1. `## Claim`: C-n. What the node asserts. Must be falsifiable or marked definitional.
2. `## Mechanism`: M-n. The causal chain that produces the claim.
3. `## First principles`: FP-n. Reduction to physics, chemistry, math or statistics. Give units and worked numbers. Anything that can't be reduced is tagged `EMPIRICAL-ONLY: <the measurement it rests on>`.
4. `## Assumptions`: A-n. Conditions under which the claim holds.
5. `## Falsifier`: F-n. A measurement that would show the claim wrong, with the expected result if the claim holds.
6. `## Map`: links to child, sibling and downstream nodes (wide nodes only, optional).
7. `## Not claimed`: things the node deliberately does not assert, including popular figures it declines to use.

## Status lifecycle

```
stub -> draft -> review -> merged
```

| Status | Meaning | Set by |
|---|---|---|
| `stub` | On `main`, front matter only, no claims | scaffold |
| `draft` | Authored, in a PR, before the adversary pass | author |
| `review` | Adversary objections resolved, in derivation and source checks | author |
| `merged` | Passed every stage | author, in the PR's final commit; the human merges |

- **Merged** means the file is on `main` **and** has `status: merged`. Both must be true. Nothing else counts, wherever it sits.
- A PR that changes a merged node's Claim, Mechanism, First principles or Falsifier sets the node back to `review` on its branch and goes through the pipeline again.

## Course bands (`precedence`)

| Band | Block | Contents |
|---|---|---|
| 10 | Class 1 | Print: wide and shallow (pilot) |
| 20 | Class 2 | Reflow introduction |
| 25 | Bridge | Statistics foundations and the Python data workflow; pairs with Class 2 when load allows |
| 30 | Block 3 | Materials, thermal and placement, alongside AOI and X-ray; deeper print and reflow; statistics |
| 35 | Block 3 capstones | Integrating projects for print, reflow, thermal and AOI |
| 40 | Block 4 | Reliability |
| 45 | Final capstone | Reliability capstone |

- A prereq's band must be less than or equal to the node's band.
- Within a band, order is set by the prereq graph. QUINN compiles that order.

## `eee:` prereq vocabulary

These are degree courses. A node may run alongside one (co-requisite). ELI flags any node whose math goes beyond its listed prereqs.

| Tag | Course |
|---|---|
| `eee:algebra-trig` | Precalculus: algebra and trigonometry |
| `eee:calculus-1` | Differential calculus |
| `eee:calculus-2` | Integral calculus and series |
| `eee:differential-equations` | Ordinary differential equations |
| `eee:linear-algebra` | Linear algebra |
| `eee:physics-1` | Mechanics |
| `eee:physics-2` | Thermodynamics, electricity and magnetism |
| `eee:physics-3` | Waves, optics, modern physics |
| `eee:chemistry-1` | General chemistry |
| `eee:circuits-1` | Circuit analysis |
| `eee:probability-stats` | Probability and statistics |
| `eee:programming-python` | Introductory programming (Python) |

## Sources (in node front matter)

```yaml
sources:
  - key: ipc-7525              # registry key; CITA creates the registry entry
    cite: "IPC-7525, Stencil Design Guidelines (revision to be confirmed)"
    supports: [FP-3]           # item labels this source backs
    verified: false            # CITA sets true after its check
```

- Standards are cited by designation only and never quoted.
- A claim backed only by grade-C sources cannot pass CITA.

## Assessments

These rules are binding; they answer TESS's three open questions.

1. **What counts as merged:** a node file on `main` with `status: merged`. TESS works from merged nodes only.
2. **Self-check:** two independent solves. TESS solves once. ELI solves blind, seeing only the problem file. If the answers match, the item passes. If they don't, the item is `blocked:mismatch`: both post their reasoning, and it is resolved before release.
3. **Layout:**

```
courses/class-<NN>-<slug>/
  syllabus.md                      QUINN
  assessments/
    readings.md                    TESS
    homework-<NN>.md               TESS
    homework-<NN>-solutions.md     TESS
    exam-<NN>.md                   TESS
    exam-<NN>-solutions.md         TESS
```

- `<NN>` is two digits, starting at `01`.
- Every item carries `nodes: [<node-id>, ...]`, listing the nodes it tests.
- Solutions never go in the same file as the problems.

**Blind-solve order** (one assessment PR):

1. TESS opens the PR with the problem file only.
2. ELI posts its blind solve as a PR comment, with final answers marked. ELI must not open any `*-solutions.md` file first. If a solutions file already exists on the branch when ELI starts, blindness is broken: ELI stops and reports to LIAM.
3. TESS commits the solutions file.
4. TESS compares the two solves item by item. Every item must match before `stage:ready`.

**Item format:**

```markdown
### Q<n>  (points: <p>)  nodes: [print.stencil.area-ratio]
<problem text>
```

**Item mix per exam:**

- Recall is at most 20% of points.
- Every exam has at least one item where the student must name the measurement that would falsify a claim.
