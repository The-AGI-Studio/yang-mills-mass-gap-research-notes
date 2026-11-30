# Cycle 13. Lean checks the coupling conversion

We asked Lean to check how two papers express the strength of the same lattice interaction. It confirmed the factor of four and that the strict condition fails at the boundary. This is a machine-checked statement about the coupling arithmetic, and the Yang–Mills mass gap remains open.

30 November 2026. [Cycle 10 and the source conventions](cycle-10.md) · [Lean source](coupling_units.lean)

## What Lean checked

For four-dimensional $`SU(2)`$, the trace factors in Cycle 10 are $`1/2`$ in the assessed Wilson convention and $`2`$ in the strong-coupling paper. The file verifies the equality of the converted trace coefficients for every rational Wilson coefficient. The factor and thresholds are

```math
\frac{1}{2}=2\cdot\frac{1}{4},
\qquad
\beta_{\mathrm{SZZ}}=\frac{\beta_{\mathrm{W}}}{4},
\qquad
\frac{1}{48}=\frac{1}{4}\cdot\frac{1}{12}.
```

At Wilson coefficient $`1/12`$, the converted coefficient equals the lattice threshold and the rational margin is zero. The strict inequality therefore fails at equality. Lean also checked a point on each side, $`1/24`$ and $`1/6`$ in the assessed convention. At Wilson coefficient $`1/16`$, the correct conversion gives margin $`1/4`$ and the deliberately wrong conversion gives $`-1/2`$. These margin calculations use nonnegative couplings, as in the assessed tuning. Cycle 10 gives the source identification and the separate continuum-limit argument.

## Rerun and failing control

With Lean 4.8.0 on the command path, run from the repository root

```sh
lean coupling_units.lean
```

The installed Lean accepted all five declarations. Each audit lists only Lean's built-in propositional extensionality axiom, `propext`. The file adds zero axioms. In a scratch copy we made the theorem require that the deliberately wrong margin be positive, keeping the rest of the statement and its proof term. Lean rejected that copy with a type mismatch and exit status 1. Independent review of the source-to-statement correspondence remains pending.
