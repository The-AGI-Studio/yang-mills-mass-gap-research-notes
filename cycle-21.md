# Cycle 21. Lean checks the torus model bounds

We asked Lean to check the bound for two loops on the model torus and the numerical example where a growing interaction breaks it. It checked the larger bound for the two fixed interaction strengths and found that the tuned example exceeds it. This check concerns a two-dimensional gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. [Torus calculation and enumeration](cycle-20.md) · [Lean source](torus_covariance.lean)

## What the file checks

Write $`w`$ for the width, $`d`$ for the shorter separation, and $`d+k`$ for the longer one. The two areas are $`m=wd`$ and $`n=w(d+k)`$. For fixed plaquette mean $`b>0`$, write $`a=b^{-m}`$ and $`c=b^{-n}`$. The covariance numerator and denominator are $`a+c`$ and $`ac+1`$. The file verifies the second-path upper bound by cross-multiplication and applies the shorter-path ordering at $`b=1/2`$. Using the covariance formulas and the sign of the fixed-coupling change from Cycle 20, its integer inequality gives

```math
 C_{1/2}(m,n)-C_{1/4}(m,n)\le 2\cdot2^{-m}.
```

On the three-by-four torus at separation two, the fixed-coupling error is $`2113921152/68736258049`$. Lean checks that it exceeds the cylinder bound $`1/64`$ and is at most the torus bound $`1/32`$. For the tuned mean $`11/12`$, it checks the exact error $`1828858412180832256/2084963360096846897`$ and that this exceeds $`1/32`$. The probability law for the torus, the sign of the fixed-coupling change, and the general tuned lower bound from Bernoulli's inequality are derived separately in Cycle 20.

## Rerun and failing control

With Lean 4.8.0 on the command path, run this command from the repository root.

```sh
lean torus_covariance.lean
```

Lean accepted all eight declarations. The file adds no axioms and prints this exact audit.

```text
'TorusCovariance.oneLePower' does not depend on any axioms
'TorusCovariance.shorterPower' depends on axioms: [propext]
'TorusCovariance.covarianceEnvelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusCovariance.secondPathEnvelope' does not depend on any axioms
'TorusCovariance.localEnvelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusCovariance.torusLocalEnvelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusCovariance.threeByFourTorus' depends on axioms: [propext]
'TorusCovariance.sizeDependentControl' depends on axioms: [propext]
```

The false variant replaces `equalErrorDen 11 12 6 < 32 * equalErrorNum 11 12 6` with `32 * equalErrorNum 11 12 6 ≤ equalErrorDen 11 12 6`. It requires the tuned error to fit within the fixed-coupling bound, using the same proof term. Lean detected the false inequality and exited with status 1. Independent review of this cycle is pending.
