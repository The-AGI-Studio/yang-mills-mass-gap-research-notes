# Cycle 15. Lean checks the chain covariance bounds

We asked Lean to check how quickly the covariance error falls in the model chain. It accepted the bound for every separation and rejected using it for the whole-chain change. This is a machine-checked statement about the chain model, and the Yang–Mills mass gap remains open.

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

Lean accepted all five declarations. The audit lists only Lean's standard `Classical.choice`, `propext` and `Quot.sound`. The file adds no axioms. In a scratch copy, we replaced `localNumerator 8 < globalError 8` with `globalError 8 < localNumerator 8` and kept the rest of the statement and its proof term. Lean rejected the false comparison with exit status 1. Independent review of this cycle is pending.
