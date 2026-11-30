# Cycle 35. Lean checks local influence across widths

We asked Lean to check how much one square face remembers in the one-cube and three-cube-wide models. It confirmed the increase in the coupled model and checked that the local response stays the same in the independent-strip control, even though a whole-section event changes more. These checks concern finite slab models, and width-independent decay and the Yang–Mills mass gap remain open.

30 November 2026. **Classification: machine-checked statements about an exact model.** [Width comparison and numerical sweep](cycle-34.md) · [Lean source](plaquette_width.lean)

## What Lean checks

At $`b=1/2`$ with a free terminal boundary, Lean checks these local influences at separations one and two.

| Width | One layer | Two layers |
| ---: | ---: | ---: |
| 1 | $`16/341`$ | $`192/90037`$ |
| 3 | $`3267/58483`$ | $`1817323/628544427`$ |

The width-three comparisons check the extrema across all eight starting states at both separations. The ratios of the second column of values to the first compare how much influence remains between these two measured separations. Lean checks that this ratio, as well as the one-layer value, is larger at width three.

For three independent strips, Lean checks each product row's central positive probability against the one-strip row. The exact local difference is $`16/341`$. It also checks that the all-positive event gives a strictly larger difference between the two homogeneous starting states. This finite check does not need the maximum over whole-section events.

The widths through five, whole-row maxima and decimal approximations in Cycle 34 come from the Python sweep. The arbitrary-width factorization for independent strips and its concentration argument are analytic. The four-dimensional context remains based on the cited sources in the research map. [Research map](research-map.md)

## Rerun and failing control

Use Lean 4.8.0 and run from the repository root.

```sh
lean plaquette_width.lean
```

Lean accepted six statements. Each has an empty axiom list, as shown by `#print axioms`.

```text
'PlaquetteWidth.onePlaquetteDiameters' does not depend on any axioms
'PlaquetteWidth.threePlaquetteDiameters' does not depend on any axioms
'PlaquetteWidth.wideningChangesLocalDiameter' does not depend on any axioms
'PlaquetteWidth.widthThreeRetainsLargerFraction' does not depend on any axioms
'PlaquetteWidth.independentProjection' does not depend on any axioms
'PlaquetteWidth.wholeCrossSectionCanChangeMore' does not depend on any axioms
```

For the failing control, replace `16 * 58483 < 3267 * 341` with `3267 * 341 ≤ 16 * 58483` and retain `by decide`. This requires the coupled width-three influence to stay at or below width one. Lean rejected the inequality as false and exited with status 1. Independent review of this cycle is pending.
