# Class 1: Print (wide, shallow)

QUINN compiles this file from merged nodes (on `main` with `status: merged`). Until a node merges, it appears below only as planned scope.

## Compiled (merged nodes)

None yet.

## Planned scope (band 10, 15 leaves, 104 est. hours)

| Node | Title | Hours | Prereqs |
|---|---|---|---|
| `print.overview.defect-taxonomy` | Print defect taxonomy and what each implies | 6 | `print.overview.process-map` |
| `print.overview.process-map` | Solder paste printing: the process as a whole | 8 | `eee:algebra-trig` |
| `print.paste.composition` | Paste composition: alloy powder, flux vehicle, weight vs volume loading | 7 | `print.overview.process-map`, `eee:chemistry-1` |
| `print.paste.handling` | Paste handling: storage, thaw, stencil life, abandon time | 6 | `print.paste.composition` |
| `print.paste.particle-size` | Powder size classes and the aperture-to-particle rule | 6 | `print.paste.composition` |
| `print.paste.rheology` | Paste rheology: shear thinning, thixotropy, why paste rolls | 8 | `print.paste.composition`, `eee:calculus-1` |
| `print.process.cleaning` | Under-stencil cleaning: frequency, method, effect on defects | 6 | `print.overview.defect-taxonomy` |
| `print.process.separation` | Separation speed and distance, gasketing, snap-off | 6 | `print.stencil.area-ratio` |
| `print.process.squeegee` | Squeegee mechanics: angle, pressure, speed, aperture fill | 8 | `print.paste.rheology` |
| `print.process.support-alignment` | Board support, tooling and fiducial alignment | 6 | `print.overview.process-map` |
| `print.spi.measurement-principles` | SPI measurement: profilometry, height, area, volume, reference plane | 8 | `print.overview.process-map`, `eee:algebra-trig` |
| `print.stencil.aperture-design` | Aperture design: reductions, shapes, windowpanes, step stencils | 8 | `print.stencil.area-ratio`, `print.paste.particle-size` |
| `print.stencil.area-ratio` | Area ratio, aspect ratio and paste release | 8 | `print.overview.process-map` |
| `print.stencil.fabrication` | Stencil fabrication: laser-cut, electroformed, wall finish, coatings | 6 | `print.stencil.area-ratio` |
| `print.stencil.thickness-selection` | Choosing stencil thickness for mixed component sizes | 7 | `print.stencil.aperture-design` |
