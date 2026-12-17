---
id: print.overview.process-map
title: "Solder paste printing: the process as a whole"
kind: leaf
parent: print.overview
type: process
precedence: 10
weight: 3
est_hours: 8
prereqs:
  - eee:algebra-trig
scope: "Wide, shallow map of the print step: inputs, outputs, the variables that set deposit volume, where each goes deep."
status: draft
source_needed: true
sources:
  - key: lee-2002
    cite: "Ning-Cheng Lee, Reflow Soldering Processes and Troubleshooting: SMT, BGA, CSP and Flip Chip Technologies, Newnes, 2002 (printing and paste chapters; locator to be confirmed)"
    supports: [C-1, C-2, M-4, M-5, M-6]
    verified: false
  - key: ipc-7525
    cite: "IPC-7525, Stencil Design Guidelines (revision to be confirmed)"
    supports: [FP-2, FP-3]
    verified: false
  - key: j-std-005
    cite: "J-STD-005, Requirements for Soldering Pastes (revision to be confirmed)"
    supports: [FP-4]
    verified: false
  - key: sac305-density
    cite: "[UNSOURCED: SAC305 density, alloy supplier datasheet or handbook]"
    supports: [FP-4]
    verified: false
  - key: flux-vehicle-density
    cite: "[UNSOURCED: typical flux vehicle density, paste manufacturer data]"
    supports: [FP-4]
    verified: false
---

## Scope

This node is a map, not a manual. It covers what goes into the print step, what comes out, which variables set deposit volume, and where each topic is covered in depth. It gives no recipes.

## Claim

**C-1.** Printing sets the solder volume available to every printed joint. The deposit volume is the aperture volume times the transfer efficiency (FP-1):

- **Aperture volume** is fixed by stencil design.
- **Transfer efficiency** is set by how completely the aperture fills and how cleanly it releases.

**C-2.**
- **Fill** is governed mainly by paste rheology and squeegee conditions: pressure, speed and blade angle.
- **Release** is governed mainly by:
  - the area ratio (FP-2);
  - aperture wall finish;
  - separation speed and distance;
  - stencil cleanliness.

**C-3.** After printing and before reflow, normal process steps cannot add solder to a pad. Volume can only be lost or moved: by smear, wipe-off, slump or placement squeeze-out. So a volume error made at print can only be:

- detected (SPI);
- corrected by reprinting;
- prevented upstream by stencil and process design.

Downstream steps cannot fix it. This is a conservation statement; adding material by dispensing or jetting is outside this node.

## Mechanism

**M-1. Load and support.** The board is clamped and supported from below. An unsupported board flexes under squeegee pressure. Flex breaks the seal between board and stencil, so paste escapes under the stencil and causes smear and bridges.

**M-2. Align.** Vision locates fiducials on the board and stencil and corrects the offset. Any residual misalignment puts part of each deposit off its pad.

**M-3. Gasket.** The board is raised against the stencil underside, usually in contact (zero gap). Snap-off printing is a variant: a small gap closed by the squeegee. A good gasket at every aperture edge keeps paste inside the aperture outline.

**M-4. Fill.** The squeegee drives a rolling bead of paste across the stencil:

1. Paste is shear-thinning: its viscosity drops under the shear in the roll, so it flows.
2. Pressure builds in the wedge between blade and stencil and pushes paste down into the apertures.
3. The blade shears the paste off flush with the stencil top.

Fill is incomplete when:

- the paste is too stiff;
- the travel is too fast for the paste to flow in;
- the pressure is too low to fill;
- the pressure is too high, so the blade scoops paste out of wide apertures.

**M-5. Separate.** The board moves away from the stencil. The paste in each aperture is held two ways:

- by adhesion to the pad, over the aperture's open area;
- by adhesion and friction on the aperture walls, over perimeter × thickness.

The deposit releases when the pad side wins. Paste is viscoelastic, so the outcome also depends on separation speed.

**M-6. Clean.** Paste builds up at the aperture exits on the stencil underside. Periodic under-wipes remove it. Without them it prints onto the board as smear and bridges.

**M-7. Inspect.** SPI measures height, area and volume for each deposit and compares them with limits. The data can drive offset correction and cleaning triggers.

**M-8. Hand-off.** The deposit then has to survive two later steps: placement, where the part squeezes paste outward, and preheat, where paste can slump. Both belong to downstream nodes (see Map).

## First principles

**FP-1. Deposit volume.**

    V_dep = A_ap · t · TE

| Symbol | Meaning |
|---|---|
| A_ap | aperture open area |
| t | stencil thickness |
| TE | transfer efficiency: deposited volume / aperture volume, dimensionless |

SPI-reported TE can exceed 1, because SPI measures against a reference plane and paste can spread beyond the aperture outline. Why is covered in `print.spi.measurement-principles`.

**FP-2. Area ratio**, the pad-side holding area over the wall-side holding area:

    AR = A_open / A_walls

| Aperture | Area ratio |
|---|---|
| Rectangle, L × W | AR = L·W / (2·(L + W)·t) |
| Circle, diameter D | AR = (π·D²/4) / (π·D·t) = D / (4·t) |
| Square, side a | AR = a / (4·t) |

- Dimensionless.
- Thickness appears only in the denominator: a thicker stencil gives a lower AR for the same opening.

**FP-3. Aspect ratio**, the smallest aperture dimension over stencil thickness:

    AsR = W_min / t

Design guidance (named: IPC-7525) commonly gives approximate minimums of AR ≈ 0.66 and AsR ≈ 1.5 for acceptable release. [UNVERIFIED: current revision and exact values.] These are heuristics, not physical constants. Paste type, wall finish and separation conditions all move the real threshold (A-4).

**FP-4. Weight loading vs volume loading.** Printing pastes are specified by metal weight fraction w, commonly about 88–90 wt% [UNVERIFIED: range; see J-STD-005 and datasheets]. The metal volume fraction is

    φ = (w / ρ_m) / (w / ρ_m + (1 − w) / ρ_f)

Worked case, with w = 0.885, ρ_m ≈ 7.4 g/cm³ (SAC305) [UNSOURCED] and ρ_f ≈ 1.0 g/cm³ (flux vehicle) [UNSOURCED, assumed]:

    w/ρ_m       = 0.885 / 7.4 = 0.1196 cm³ per g of paste
    (1 − w)/ρ_f = 0.115 / 1.0 = 0.1150 cm³ per g of paste
    φ           = 0.1196 / 0.2346 = 0.51

Sensitivity to the flux density: φ = 0.48 at 0.9 g/cm³ and 0.53 at 1.1 g/cm³.

**Consequence:** a printed deposit is about half metal by volume. Expect a reflowed joint to hold roughly half the printed deposit volume.

**FP-5. Worked example: thickness vs release.** A round aperture with D = 0.30 mm:

| Stencil t | AR = D / 4t | Aperture volume π(D/2)²t | Deposit at assumed TE = 0.85 | Metal (φ = 0.51) |
|---|---|---|---|---|
| 100 µm (≈4 mil) | 0.75 | 7.07 × 10⁻³ mm³ (7.1 nL) | 6.0 nL | 3.1 nL |
| 127 µm (5 mil) | 0.59 | 8.98 × 10⁻³ mm³ (9.0 nL) | depends on TE at AR 0.59 | — |

- TE = 0.85 is an illustrative assumption, not a measured value.
- The thicker stencil has 27% more aperture volume, but its AR is below the ~0.66 guidance, so release becomes less complete and less repeatable.
- Whether net volume rises or falls is an empirical question. F-1 tests it.
- The same thickness serves large parts that want more volume. This is the conflict worked in `print.stencil.thickness-selection`.

## Assumptions

- **A-1.** Metal stencil (laser-cut or electroformed), contact printing.
- **A-2.** Powder size suited to the smallest aperture (`print.paste.particle-size`).
- **A-3.** Board supported and gasketed (M-1, M-3).
- **A-4.** Area ratio predicts release only when everything else is held fixed. Wall finish, paste formulation, separation speed and stencil cleanliness all shift the threshold.
- **A-5.** SPI is calibrated, its reference plane is defined, and its gauge capability is known (`print.spi.limits-and-gauge`).
- **A-6.** The densities in FP-4 are nominal. Check them against the datasheet for the specific paste.

## Falsifier

**F-1** (tests C-2, FP-2):

- **Setup:** a test stencil of fixed thickness with round apertures spanning AR ≈ 0.45–1.0; one paste; fixed print parameters.
- **Measurement:** at least 30 prints, with SPI volume per aperture group; TE computed per group.
- **Expected if the claim holds:** mean TE falls and its coefficient of variation rises as AR falls, with a knee for this paste and finish somewhere near AR 0.6–0.7.
- **The claim fails if:** TE and its variation are flat across AR, within measurement uncertainty from a known gauge study.

**F-2** (tests FP-4):

- **Setup:** print isolated pads, measure deposit volume by SPI, reflow with no parts placed.
- **Measurement:** reflowed solder volume, by 3D profilometry of the domes or by cross-section.
- **Expected if the claim holds:** a reflowed-to-printed volume ratio of about 0.48–0.53, after correcting for flux residue left on the pad.
- **The claim fails if:** the ratio sits consistently outside that band beyond measurement uncertainty.

**F-3** (tests C-3):

- **The claim fails if:** a post-print step, with no material added, raises the metal mass on a pad.
- **Measurement:** weighing, or volume before and after the step.
- **Expected if the claim holds:** no increase.

## Map

| Topic | Goes deep in |
|---|---|
| Paste | `print.paste.composition`, `print.paste.particle-size`, `print.paste.rheology`, `print.paste.handling` |
| Stencil | `print.stencil.area-ratio`, `print.stencil.fabrication`, `print.stencil.aperture-design`, `print.stencil.thickness-selection` |
| Printer | `print.process.squeegee`, `print.process.separation`, `print.process.support-alignment`, `print.process.cleaning` |
| Defects | `print.overview.defect-taxonomy` |
| SPI | `print.spi.measurement-principles`, `print.spi.limits-and-gauge`, `print.spi.closed-loop` |
| Capstone | `print.spi.transfer-efficiency-doe` |
| Downstream | `placement.process.force-and-height` (squeeze-out), `reflow.defects.solder-balls-beading`, `reflow.defects.tombstoning` (volume imbalance between terminations) |

## Not claimed

- **No parameter recommendations.** Speeds, pressures and wipe frequencies are specific to the paste and the machine.
- **No defect-share figure.** A figure is widely repeated that attributes most SMT defects to printing. This node doesn't use it. [UNSOURCED: origin and evidence base.]
- **AR is not a sufficient condition.** A good area ratio is necessary for good release but doesn't guarantee it.
