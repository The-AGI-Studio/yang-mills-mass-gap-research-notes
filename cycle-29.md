# Cycle 29. Lean checks the wider slab comparison

We asked Lean to check the two-cube-wide model with and without outer layers around the measured faces. It accepted the exact comparison in which removing the outer layers pushed the covariance error above the threshold. This check concerns a finite lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: machine-checked statements about an exact model.** [Wider slab model and exact sweep](cycle-28.md) · [Lean source](wide_slab_covariance.lean)

## What Lean checks

The file models the four cross-section states and sums over the second strip before taking the covariance of the first strip. It checks the three longitudinal weight cases at $`b=2/3`$, where neither, one or both signs change across the layer. The matched example changes $`b`$ from $`1/4`$ to $`2000/2001`$, holds the two boundary multipliers and the measured separation fixed, and varies the number of outer layers. Lean checks that the four covariance determinants are nonnegative and that the denominators are positive. It checks both inequalities after clearing the denominators. With one outer layer on each side the error is below $`108/125`$. With the measured faces on the ends the error is above it.

The transfer formula and its reduction from gauge links are derived in Cycle 28. The 7,776 comparisons for volume-dependent tuning, the reported decimal approximations and the direct checks of face and link sums come from the Python calculation. The wider model has a finite set of cross-section states, and the relation to the four-dimensional construction remains based on the committee's assessment. [Committee assessment, Sections 2–3](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=3)

## Rerun and failing control

Use Lean 4.8.0 and run from the repository root.

```sh
lean wide_slab_covariance.lean
```

Lean accepted seven statements. Each declaration has an empty axiom list, as shown by the output of `#print axioms`.

```text
'WideSlabCovariance.longitudinalSameBoth' does not depend on any axioms
'WideSlabCovariance.longitudinalMixed' does not depend on any axioms
'WideSlabCovariance.longitudinalOppositeBoth' does not depend on any axioms
'WideSlabCovariance.measuredCovariancesNonnegative' does not depend on any axioms
'WideSlabCovariance.boundaryErrorExceedsEnvelope' does not depend on any axioms
'WideSlabCovariance.interiorErrorBelowEnvelope' does not depend on any axioms
'WideSlabCovariance.errorDenominatorsPositive' does not depend on any axioms
```

For the failing control, replace `108 * errorDenominator 0 < 125 * errorNumerator 0` with `125 * errorNumerator 0 ≤ 108 * errorDenominator 0` and keep `by decide`. This asks the unbuffered example to meet the interior bound. Lean rejected the comparison as false and exited with status 1. Independent review of the cycle is pending.
