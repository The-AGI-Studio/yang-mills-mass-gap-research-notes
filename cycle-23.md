# Cycle 23. Lean checks the plaquette comparisons

We asked Lean to check the arithmetic for how measurements of two small regions respond to a change in the model's interaction strength. It checked the cancellation for differences of adjacent squares and confirmed that the tuned example exceeds the bound for a fixed interaction change. This check concerns a two-dimensional gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. [Local plaquette calculation](cycle-22.md) · [Lean source](plaquette_covariance.lean)

## What the file checks

The file starts from the conditioned one- and two-plaquette moments in Cycle 22. Write $`b=p/q`$ and $`k=N-2`$. It checks the integer factorization behind the covariance formula, using $`x=p^2`$, $`x+g=q^2`$, $`r=p^k`$ and $`s=q^k`$.

```math
(xs+(x+g)r)((x+g)s+xr)=x(x+g)(r+s)^2+rs g^2.
```

It also checks that four equal cross terms cancel with signs plus, minus, minus, plus. Exchangeability of the model law makes precisely that identity apply to the two disjoint plaquette differences.

On the three-by-four torus, the baseline has plaquette mean $`1/4`$. The file checks the exact errors for means $`1/2`$ and $`11/12`$ as rationals. They are about $`0.000548`$ and $`0.005846`$ respectively. The first fits the threshold $`1/1024`$ and the second exceeds it.

The gauge-law derivation and the general inverse-square bounds are worked out in Cycle 22. Its exact enumeration checks finitely many tori and separations. The discussion of which local observables occur in the assessed four-dimensional construction remains tied to the committee's cited account.

## Rerun and failing control

With Lean 4.8.0 on the command path, run this command from the repository root.

```sh
lean plaquette_covariance.lean
```

Lean accepted all six declarations. The file adds no axioms and prints this exact audit.

```text
'PlaquetteCovariance.covarianceFactorization' depends on axioms: [propext, Classical.choice, Quot.sound]
'PlaquetteCovariance.exchangeableFourTerm' depends on axioms: [propext, Classical.choice, Quot.sound]
'PlaquetteCovariance.twelvePlaquetteExponent' does not depend on any axioms
'PlaquetteCovariance.twelvePlaquetteBaseline' depends on axioms: [propext]
'PlaquetteCovariance.fixedCouplingControl' depends on axioms: [propext]
'PlaquetteCovariance.tunedCouplingFailure' depends on axioms: [propext]
```

The false variant replaces `errorDen 11 12 10 < 1024 * errorNum 11 12 10` with `1024 * errorNum 11 12 10 ≤ errorDen 11 12 10`. It asks the tuned example to obey the fixed-strength bound and leaves the proof term unchanged. Lean detected the false inequality and exited with status 1. Independent review of this cycle is pending.
