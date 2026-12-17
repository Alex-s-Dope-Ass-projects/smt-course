# smt-course

This is a self-directed, university-level course on lead-free SMT PCBA production: print, reflow, thermal, materials, placement, AOI, X-ray, statistics and reliability. The goal is expert-level judgment across the whole chain, built from first principles and checked against measurement.

The course is a graph of **nodes** in `tree/`. Each node makes falsifiable claims, gives its mechanism, reduces the claims to first principles, and cites verified sources. Nodes are written by an author (Opus, through the human), attacked and checked by five role bots, coordinated by a liaison bot, and merged only by the human.

**Personal lane only.** The course uses public and purchased sources. No employer data, procedures or files.

## Course order

| Order | Block | Band | Leaves | Est. hours |
|---|---|---|---|---|
| 1 | Class 1: Print, wide and shallow (pilot) | 10 | 15 | 104 |
| 2 | Class 2: Reflow introduction | 20 | 12 | 82 |
| 3 | Bridge: statistics foundations, Python data workflow (pairs with Class 2 when load allows) | 25 | 4 | 31 |
| 4 | Block 3: materials, thermal, placement alongside AOI and X-ray; deeper print and reflow; statistics | 30 | 83 | 582 |
| 5 | Block 3 capstones | 35 | 4 | 40 |
| 6 | Reliability | 40 | 8 | 59 |
| 7 | Final capstone | 45 | 1 | 10 |

Two classes can run at once when the load allows. Within a band, order follows the prereq graph.

## Domains

| Domain | Leaves | Est. hours |
|---|---|---|
| Reflow | 21 | 148 |
| AOI and vision | 20 | 145 |
| Print and SPI | 18 | 129 |
| Materials | 16 | 108 |
| Thermal | 15 | 107 |
| Statistics and measurement | 11 | 84 |
| X-ray | 10 | 71 |
| Reliability | 9 | 69 |
| Placement | 7 | 47 |
| **Total** | **127** | **908** |

- **Hours:** 908 estimated, against a target of about 600–800. The extra is deliberate padding: leaves will merge, split and be cut as authoring proceeds.
- **Checking the numbers:** run `python tools/check_tree.py --markdown` to regenerate these tables.

## Pipeline

One node per PR:

1. The author opens the PR (`status: draft`).
2. **SAL** attacks it.
3. The author revises.
4. **ELI** checks derivations.
5. **CITA** verifies sources.
6. The human merges.

**TESS** writes assessments from merged nodes. **ELI** solves every assessment item blind as a second check. Full rules are in [`AGENTS.md`](AGENTS.md); formats are in [`schema.md`](schema.md).

## Bots

| Name | Role |
|---|---|
| LIAM | Liaison: orchestrates the bots, single point of contact for the human |
| QUINN | Registrar: queue, labels, syllabi, buy list, weekly status |
| SAL | Adversary: attacks drafts, keeps `known-bad.md` |
| CITA | Librarian: verifies and grades sources, keeps `sources/registry.yaml` |
| ELI | Derivation checker: units, recomputation, first-principles reduction, blind solves |
| TESS | Examiner: readings, homework, exams, solutions |

- Bots start in **STANDBY** and act only after `ACTIVATE <NAME>` from the human.
- Each bot's instruction field holds the short block in [`prompts/bootloader.md`](prompts/bootloader.md). On activation, the bot reads its full instructions from `prompts/`.

## Layout

```
AGENTS.md               rules for every agent (binding)
schema.md               node format, status lifecycle, bands, assessments
known-bad.md            commonly repeated wrong claims (SAL)
tree/                   the course graph: domain / branch / leaf
courses/                compiled syllabi (QUINN) and assessments (TESS)
sources/registry.yaml   verified sources (CITA)
docs/                   status, buy list, adversary log
prompts/                bot instructions
tools/check_tree.py     tree validator and totals
```

## Using it

- **Study:** open `courses/class-01-print/syllabus.md` and work through the merged nodes in order. Assessments are in `courses/<class>/assessments/`.
- **Check the tree:** `pip install pyyaml`, then `python tools/check_tree.py`.
- **Standards** (IPC-A-610, J-STD-001, IPC-7525, IPC-7530, IPC-7095, J-STD-033 and others) are named and cited by section. They are never quoted.
