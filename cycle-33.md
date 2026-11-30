# Cycle 33. Lean checks the width-three comparison

We asked Lean to check the wider slab model and the control with no weights on cross-section faces. It accepted the wider comparison at three parameter values, found a case that exceeds the old limit, and rejected extending the weighted bound to the control. These checks concern a fixed-width gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: machine-checked statements about an exact model.** [Width-three derivation and exact sweep](cycle-32.md) · [Lean source](width_three_block.lean)

## What Lean checks

For all 64 entries of the three-layer transfer matrix at each of $`b=1/4`$, $`b=1/2`$ and $`b=2000/2001`$, Lean checks that the reference entries are positive and that $`R_{s,t}\le(A^3)_{s,t}\le64R_{s,t}`$. It also checks the exact all-negative to all-negative entry at $`b=1/4`$ and finds that it exceeds $`16R_{s,t}`$. This is the failed attempt to reuse the width-two comparison factor.

For the control at separation $`180`$, Lean checks the positive denominator and compares the exact covariance error $`(4682/4683)^{720}-(1/4)^{720}`$ with $`2(63/64)^{60}`$ by multiplying through by the denominators. It verifies that the error exceeds the bound.

The transfer reduction from gauge links, the comparison for arbitrary parameter values and the step from that comparison to covariance decay are analytic arguments in Cycle 32. The seven-coupling sweep, direct sums and decimal values are finite computations. The account of the four-dimensional construction remains based on the committee assessment. [Committee assessment, Sections 2–3](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=3)

## Rerun and failing control

Use Lean 4.8.0 and run from the repository root.

```sh
lean width_three_block.lean
```

Lean accepted six statements. Each has an empty axiom list, as shown by `#print axioms`.

```text
'WidthThreeBlock.blockCertificateQuarter' does not depend on any axioms
'WidthThreeBlock.blockCertificateHalf' does not depend on any axioms
'WidthThreeBlock.blockCertificateStress' does not depend on any axioms
'WidthThreeBlock.widthTwoConstantFails' does not depend on any axioms
'WidthThreeBlock.fieldFreeErrorExceedsBlockEnvelope' does not depend on any axioms
'WidthThreeBlock.fieldFreeDenominatorPositive' does not depend on any axioms
```

For the failing control, replace the field-free comparison with `64 ^ 60 * fieldFreeErrorNumerator ≤ 2 * 63 ^ 60 * fieldFreeErrorDenominator` and keep `by decide`. This requires the field-free example to satisfy the weighted bound. Lean rejected the comparison as false and exited with status 1. Independent review of this cycle is pending.
