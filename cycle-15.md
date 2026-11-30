# Cycle 15. Lean checks the chain covariance bounds

We asked Lean to check how quickly the covariance error falls in the model chain. Lean accepted the bound for the nearest-neighbor change at every positive separation. At distance eight, it checked that the whole-chain change exceeds that bound. This is a machine-checked statement about the chain model, and the Yang–Mills mass gap remains open.

30 November 2026. [Chain model and exact enumeration](cycle-14.md) · [Lean source](chain_covariance.lean)

## What Lean checked

The file checks the recurrence for the product of the mean numerators of independent bonds. For the covariance expressions from Cycle 14, it uses the same positive denominator $`D_d=16\cdot4^d`$ everywhere. The original, nearest-neighbor and whole-chain covariances have numerators $`16`$, $`16\cdot2^d`$ and $`15+4^d`$, respectively. Let $`E_{\mathrm{local}}(d)`$ and $`E_{\mathrm{global}}(d)`$ denote the two covariance increases after division by $`D_d`$. Lean checks the bounds by cross-multiplication over the natural numbers and checks the two distance-eight values as exact rationals.

```math
E_{\mathrm{local}}(d)\le 2^{-d},\qquad E_{\mathrm{global}}(d)\ge 3/64 \qquad (d\ge 1).
```

The bounds apply to every positive separation admitted by the open chain because the covariance expressions depend on the separation alone. At distance eight, the errors are $`255/65536`$ and $`65535/1048576`$. The whole-chain error exceeds the nearest-neighbor envelope $`1/256`$ there. Cycle 14 gives the Gibbs-law calculation that supplies the covariance expressions and the derivative with respect to the coupling. The Lean file starts from the bond recurrence and the covariance numerators.

## Rerun and failing control

With Lean 4.8.0 on the command path, run from the repository root.

```sh
lean chain_covariance.lean
```

Lean accepted all five declarations. The file adds no axioms. The independent replay reported these exact dependencies.

```text
'ChainCovariance.bondProductEqPower' depends on axioms: [propext]
'ChainCovariance.powerPositive' does not depend on any axioms
'ChainCovariance.localDifferenceAndBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChainCovariance.globalFloor' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChainCovariance.distanceEight' depends on axioms: [propext]
```

In a scratch copy, we replaced `localNumerator 8 < globalError 8` with `globalError 8 < localNumerator 8` and kept the rest of the statement and its proof term. Lean rejected the false comparison with exit status 1. The independent reviewer reproduced the rejection and also obtained exit status 1 by changing the whole-chain error numerator from 65535 to 65534.
