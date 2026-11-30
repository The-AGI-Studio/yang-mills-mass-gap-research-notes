# Cycle 31. Lean checks the three-layer comparison

We asked Lean to check the three-layer comparison and the model where we removed the cross-section weights. It accepted the comparison at three exact parameter values and rejected applying the weighted bound to the control. This check concerns a finite lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: machine-checked statements about an exact model.** [Transfer argument and exact checks](cycle-30.md) · [Lean source](wide_slab_block.lean)

## What Lean checks

The file checks $`R_{s,t}\le(A^3)_{s,t}\le16R_{s,t}`$ for all 16 matrix entries at each of $`b=1/4`$, $`b=865/866`$ and $`b=2000/2001`$. It also checks that the analogous factor of $`16`$ fails in two layers for the mixed-sign state in the last case. These matrix checks use integer face weights and avoid division.

For the field-free case at separation $`48`$, Lean checks the exact error $`(865/866)^{192}-(1/4)^{192}`$ against $`2(15/16)^{16}`$ by clearing the positive denominator. It accepts that the error exceeds the bound. The approximate values $`0.801046`$ and $`0.712148`$ come from the Python calculation.

Cycle 30 gives the analytic comparison for all values of the parameter, the step from a transfer matrix to covariance decay, and the field-free covariance formula at arbitrary length. The broader sweep of seven couplings and 24 weighted covariance comparisons is numerical. The relation to the four-dimensional construction remains based on the committee assessment. [Committee assessment, Sections 2–3](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=3)

## Rerun and failing control

Use Lean 4.8.0 and run from the repository root.

```sh
lean wide_slab_block.lean
```

Lean accepted six statements. Each has an empty axiom list, as shown by `#print axioms`.

```text
'WideSlabBlock.blockCertificateQuarter' does not depend on any axioms
'WideSlabBlock.blockCertificateTuned' does not depend on any axioms
'WideSlabBlock.blockCertificateStress' does not depend on any axioms
'WideSlabBlock.twoStepControlFails' does not depend on any axioms
'WideSlabBlock.fieldFreeErrorExceedsBlockEnvelope' does not depend on any axioms
'WideSlabBlock.fieldFreeDenominatorPositive' does not depend on any axioms
```

For the failing control, replace the field-free comparison with `16 ^ 16 * fieldFreeErrorNumerator ≤ 2 * 15 ^ 16 * fieldFreeErrorDenominator` and keep `by decide`. This asserts that the control meets the weighted bound. Lean rejected it as false and exited with status 1. Independent review of the cycle is pending.
