# Cycle 17. Lean checks the ring covariance bounds

We asked Lean to check how closing the model chain into a ring changes the error bounds. It checked the larger bound for neighboring interactions and confirmed two failures at points halfway around the ring. This is a machine-checked statement about a spin model, and the Yang–Mills mass gap remains open.

30 November 2026. [Periodic-chain calculation](cycle-16.md) · [Lean source](periodic_covariance.lean)

## What Lean checks

Write $`d`$ for the shorter path and $`e=d+k`$ for the longer one. Cycle 16 derives the covariance from the probability law on the ring. The Lean file starts with its numerator and denominator. For reciprocal bond weights $`a=b^{-d}`$ and $`c=b^{-e}`$, these are $`a+c`$ and $`ac+1`$. Lean checks $`a(a+c)\le 2(ac+1)`$ when $`a\le c`$, and checks the upper bound for the second path by multiplying through its positive denominators.

Let $`E_{\mathrm{local}}`$ be the change from bond mean $`1/4`$ to $`1/2`$, and $`E_{\mathrm{ring}}`$ the change from rewarding whole-ring alignment. With the covariance formulas and sign from Cycle 16, the integer inequalities encode

```math
E_{\mathrm{local}}(d,e)\le 2\cdot2^{-d},\qquad E_{\mathrm{ring}}(d,e)\ge 1/32 \qquad (1\le d\le e).
```

At the eight-site antipodes, the local error $`1965600/16843009`$ exceeds the old $`1/16`$ bound. At the sixteen-site antipodes, the checked errors are $`2190433190400/281479271743489`$ and $`4294836225/68719476752`$. The former is within the periodic bound $`1/128`$ and the latter exceeds it. The file checks these values as exact rationals and the inequalities by cross-multiplication. The probability-law derivation and the limiting antipodal prefactor in Cycle 16 are separate calculations.

## Rerun and failing control

From the repository root with Lean 4.8.0 on the command path, run

```sh
lean periodic_covariance.lean
```

Lean accepted all eight declarations. The file adds no axioms and prints the exact audit below.

```text
'PeriodicCovariance.oneLePower' does not depend on any axioms
'PeriodicCovariance.shorterPower' depends on axioms: [propext]
'PeriodicCovariance.covarianceEnvelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'PeriodicCovariance.secondPathEnvelope' does not depend on any axioms
'PeriodicCovariance.localEnvelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'PeriodicCovariance.wholeRingFloor' depends on axioms: [propext, Classical.choice, Quot.sound]
'PeriodicCovariance.eightSiteAntipodes' depends on axioms: [propext]
'PeriodicCovariance.sixteenSiteAntipodes' depends on axioms: [propext]
```

The false variant replaces `alignedDen 8 8 < 128 * alignedNum 8 8` with `128 * alignedNum 8 8 ≤ alignedDen 8 8`, requiring the whole-ring control to satisfy the periodic bound. The rest of the statement and its proof term are unchanged. Lean detected the false inequality and exited with status 1. Independent review of this cycle is pending.
