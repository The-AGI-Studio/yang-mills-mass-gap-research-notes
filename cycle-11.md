# Cycle 11. A Lean check of the two-probe calculation

We used Lean to check the two-probe calculation from Cycle 8 with exact fractions. Lean accepted that each probe falls below the threshold and their difference exceeds it. This is a machine-checked statement about a finite model, and the real Yang–Mills mass gap remains open.

30 November 2026. [Cycle 8 model and separate Python check](cycle-08.md) · [Lean source](two_probe.lean)

## The exact statement

The file uses rational coordinates $`(u_f,u_s)`$ in an orthogonal basis with fast and slow modes. The pairing includes the squared weights, so the coordinates are rational. The pairing and transfer of the model are

```math
\langle u,v\rangle=\frac{15}{16}u_fv_f+\frac{1}{16}u_sv_s,
\qquad
Tv=(v_f/4,7v_s/8).
```

For any of the three nonzero probes in the statement, the one-step ratio is $`r(v)=\langle v,Tv\rangle/\langle v,v\rangle`$. The two probes $`v_+=(1,1)`$ and $`v_-=(1,-1)`$ each have squared norm $`1`$. Their difference is $`(0,2)`$ and has squared norm $`1/4`$. The target comparison is

```math
r(v_+)=r(v_-)=\frac{37}{128}<\frac{3}{4}<\frac{7}{8}=r(v_+-v_-).
```

The separate checks accept both probes. Their difference cancels the fast mode and fails the same threshold. The file also states explicitly that the difference ratio cannot be at most $`3/4`$.

## Reproduce the check

From the repository root, with Lean 4.8.0 on the command path, run

```sh
lean two_probe.lean
```

The file uses Lean’s bundled rational arithmetic and kernel reduction on the closed arithmetic comparisons. The printed axiom audit for each theorem lists only Lean’s built-in propositional extensionality axiom, `propext`. The file introduces zero axioms. An independent review of the statement-to-model correspondence remains pending. [Clay Mathematics Institute problem status](https://www.claymath.org/millennium/yang-mills-the-maths-gap/)

For the failing control, a scratch copy reversed the third comparison in `diagonalTestInsufficient` to `ratio difference < threshold` and kept the same proof term. Lean rejected that copy with a type mismatch and exit status 1. The published file also checks explicitly that the difference fails the threshold.
