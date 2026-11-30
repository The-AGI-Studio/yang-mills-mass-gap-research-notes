# Cycle 27. Lean checks the interior slab comparison

We asked Lean to check the model calculation with and without an extra cube on either side of the measured faces. It accepted the comparison showing that the error crosses the distance-two threshold when both outer cubes are removed. This check concerns the narrow gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: machine-checked statements about an exact model.** [Interior model and derivation](cycle-26.md) · [Lean source](slab_interior_covariance.lean)

## What the file checks

The finite calculation uses the measured table from Cycle 26 with signs ordered positive then negative. Both runs use $`u=(1,256064)`$ and $`v=(1,262144)`$ as boundary multipliers. Lean compares the change in covariance between $`b=1/4`$ and $`b=2000/2001`$ at separation two. The error is below $`108/125`$ with one outer cube on each side and above $`108/125`$ when the measured plaquettes sit at the ends. The exact comparisons use integers with the squared table totals cleared from the denominators. Lean also checks that the denominators are positive in both examples and that multiplying three bounds on nonnegative integers preserves their order.

Cycle 26 gives the reduction from constrained plaquette weights to a transfer matrix and the analytic argument for arbitrary outer lengths and boundary weights. Its 2,700 sampled interior comparisons and three raw face sums are separate finite computations. The scope of the four-dimensional construction is taken from the cited assessment. [Committee assessment, Sections 2–3](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=3)

## Rerun and failing control

Use Lean 4.8.0 and run from the repository root.

```sh
lean slab_interior_covariance.lean
```

Lean accepted six statements. The source adds zero axioms. The exact output of `#print axioms` for the accepted declarations is below.

```text
'SlabInteriorCovariance.factorProductBound' does not depend on any axioms
'SlabInteriorCovariance.boundaryErrorExact' depends on axioms: [propext]
'SlabInteriorCovariance.boundaryErrorExceedsEnvelope' does not depend on any axioms
'SlabInteriorCovariance.interiorErrorExact' depends on axioms: [propext]
'SlabInteriorCovariance.interiorErrorBelowEnvelope' does not depend on any axioms
'SlabInteriorCovariance.errorDenominatorsPositive' does not depend on any axioms
```

To replay the failing control, replace `108 * errorDenominator 0 0 < 125 * errorNumerator 0 0` with `125 * errorNumerator 0 0 ≤ 108 * errorDenominator 0 0` and keep the `decide` line. This asks the boundary case to meet the interior threshold. Lean rejected the comparison as false and exited with status 1. Independent review of the cycle is pending.
