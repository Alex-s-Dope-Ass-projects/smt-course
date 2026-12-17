# Class 2: Reflow introduction

QUINN compiles this file from merged nodes (on `main` with `status: merged`). Until a node merges, it appears below only as planned scope.

## Compiled (merged nodes)

None yet.

## Planned scope (band 20, 12 leaves, 82 est. hours)

| Node | Title | Hours | Prereqs |
|---|---|---|---|
| `reflow.defects.graping-cold-joints` | Graping, cold and grainy joints: insufficient reflow signatures | 6 | `reflow.profile.tal-peak-tradeoffs` |
| `reflow.defects.non-wetting-dewetting` | Non-wetting vs dewetting | 6 | `reflow.fundamentals.wetting` |
| `reflow.defects.solder-balls-beading` | Solder balls and mid-chip beading | 6 | `reflow.fundamentals.flux-chemistry`, `print.overview.defect-taxonomy` |
| `reflow.defects.tombstoning` | Tombstoning: torque balance on chip components | 7 | `reflow.fundamentals.wetting` |
| `reflow.fundamentals.flux-chemistry` | Flux chemistry: activators, vehicles, activation window, residues | 7 | `reflow.fundamentals.what-reflow-does`, `print.paste.composition` |
| `reflow.fundamentals.wetting` | Wetting physics: contact angle, surface energy, oxide barriers | 8 | `reflow.fundamentals.what-reflow-does`, `eee:physics-1` |
| `reflow.fundamentals.what-reflow-does` | What reflow does: activation, wetting, coalescence, IMC, solidification | 7 | `print.overview.process-map`, `eee:chemistry-1` |
| `reflow.profile.anatomy` | Profile anatomy: preheat, soak, ramp, time above liquidus, peak, cooling | 7 | `reflow.fundamentals.what-reflow-does` |
| `reflow.profile.cooling-rate` | Cooling rate and joint microstructure | 6 | `reflow.profile.anatomy` |
| `reflow.profile.measurement` | Profiling a board: thermocouple attachment and placement | 8 | `reflow.profile.anatomy` |
| `reflow.profile.process-window` | The process window: wetting minimums vs component maximums | 7 | `reflow.profile.anatomy` |
| `reflow.profile.tal-peak-tradeoffs` | TAL and peak trade-offs: under- vs over-reflow | 7 | `reflow.profile.process-window`, `reflow.fundamentals.flux-chemistry` |
