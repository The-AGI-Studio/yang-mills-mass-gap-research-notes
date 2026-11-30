# Cycle 25. Lean checks the slab comparison

We asked Lean to check the arithmetic for two square faces at the ends of the model slab. It checked two inequalities behind the decay bound and confirmed that the three-cube error falls below the proposed floor. This check concerns a narrow lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. [Slab derivation and enumeration](cycle-24.md) · [Lean source](slab_covariance.lean)

## What the file checks

For a two-by-two endpoint table with entries $`a,b,c,d`$ and total $`Z=a+b+c+d`$, Lean verifies the identity

```math
aZ+bc=(a+b)(a+c)+ad.
```

Dividing by $`Z^2`$ gives the numerator $`ad-bc`$ for the covariance of the positive-sign indicators. Passing from indicators to signs multiplies it by four. Lean also checks the inequality $`5(q-p)\le3(q+p)`$ when $`p\le q\le4p`$, and $`4xy\le(x+y)^2`$ using $`y=x+g`$ for $`g\ge0`$. These are the two algebraic bounds on the factors of the decay rate in Cycle 24.

The Lean file builds the endpoint table by three exact transfer steps for each of the two means $`1/4`$ and $`15/16`$. It checks the exact rational covariances, the positivity of their difference, and the inequality that puts this difference, about $`0.0000039962`$, below $`1/8192`$. That threshold is the torus-style floor evaluated at the slab's 16 plaquettes.

Cycle 24 gives the gauge fixing, the uniform bound at arbitrary lengths and the side-face symmetry argument. Its independent link and face sums are finite computations. The comparison with the four-dimensional problem still uses the cited assessment for which local observables it constructs. [Committee assessment, Sections 2–3](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=3)

## Rerun and failing control

With Lean 4.8.0 on the command path, run this command from the repository root.

```sh
lean slab_covariance.lean
```

Lean accepted seven statements. The file adds no axioms. Its `#print axioms` commands reported these dependencies from Lean's standard library.

```text
'SlabCovariance.indicatorTableIdentity' depends on axioms: [propext, Classical.choice, Quot.sound]
'SlabCovariance.faceWeightRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'SlabCovariance.squareGapIdentity' depends on axioms: [propext, Classical.choice, Quot.sound]
'SlabCovariance.fourProductBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'SlabCovariance.threeCubeBaseline' depends on axioms: [propext]
'SlabCovariance.threeCubeTuned' depends on axioms: [propext]
'SlabCovariance.threeCubeError' depends on axioms: [propext]
```

The false variant replaces `8192 * errorNumerator 15 16 3 < errorDenominator 15 16 3` with `errorDenominator 15 16 3 ≤ 8192 * errorNumerator 15 16 3`. It asks the same model calculation to meet the torus-style floor and leaves the proof term unchanged. Lean's `decide` rejected that inequality as false and exited with status 1. Independent review of this cycle is pending.
