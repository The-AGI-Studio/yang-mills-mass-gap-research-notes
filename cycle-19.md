# Cycle 19. Lean checks the winding-loop model bounds

We asked Lean to check the error bounds for two loops winding around a model cylinder. It confirmed that the error from changing the small squares stays within the bound and that rewarding the whole strip for being flat exceeds it in a three-by-two example. This check concerns a finite lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. [Gauge-cylinder calculation and enumeration](cycle-18.md) · [Lean source](gauge_covariance.lean)

## What the file checks

The covariance formulas come from the finite-cylinder probability law derived in Cycle 18. Write $`m=wd`$ for the number of plaquettes between loops at separation $`d`$ on a cylinder of circumference $`w`$. The old, new local and whole-strip covariances have the common positive denominator $`16\cdot 4^m`$. Their numerators are $`16`$, $`16\cdot2^m`$ and $`15+4^m`$, respectively. The Lean file subtracts the old numerator and checks the corresponding integer inequalities for the errors

```math
E_{\mathrm{local}}(m)\le 2^{-m},\qquad E_{\mathrm{strip}}(m)\ge 3/64\qquad (w,d>0).
```

The code checks the two exact errors for $`w=3`$, $`d=2`$ as rationals. The local error $`63/4096`$ is below $`1/64`$ and the whole-strip error $`4095/65536`$ is above it. The Lean statement uses the covariance formulas as its starting point. The gauge fixing, the probability law, and the identification of the covariance with a product of plaquettes are derived in Cycle 18 and checked there by exact link enumeration on small cylinders.

## Rerun and failing control

With Lean 4.8.0 on the command path, run this command from the repository root.

```sh
lean gauge_covariance.lean
```

Lean accepted all five declarations and printed the exact dependency list below. The file adds no axioms.

```text
'GaugeCovariance.powerPositive' does not depend on any axioms
'GaugeCovariance.localDecayBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'GaugeCovariance.globalFloorAtPositiveExponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'GaugeCovariance.wholeStripFloor' depends on axioms: [propext, Classical.choice, Quot.sound]
'GaugeCovariance.threeByTwoStrip' depends on axioms: [propext]
```

The false variant replaces `denominator (area 3 2) < 64 * globalError (area 3 2)` with `64 * globalError (area 3 2) ≤ denominator (area 3 2)`. It asks the whole-strip control to satisfy the local envelope for the same cylinder and keeps the other comparisons and the proof term unchanged. Lean detected the false inequality and exited with status 1. Independent review of this cycle is pending.
