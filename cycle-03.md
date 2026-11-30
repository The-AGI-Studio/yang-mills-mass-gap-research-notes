# Cycle 3. Compact time windows survive refinement

30 November 2026. [Cycle 2 correlation bound](cycle-02.md) · [Cycle 1 transfer model](cycle-01.md) · [Exact check](continuum_window.py)

**Classification: computation and failed attempt.** In the same exact transfer model, a continuity bound in physical time survives continuum scaling. A common positive exponential rate fails. The result concerns the transfer model alone.

## The compact-window estimate

Use the Cycle 1 coefficients $`r_{n,k}=1-1/(nk)`$ for $`1\le k\le n`$ at spacing $`a=1/n`$. Take the same fixed probe with squared components $`2^{-k}`$. Its truncations have grid-time correlation

```math
C_n(j/n)=\sum_{k=1}^{n} 2^{-k} r_{n,k}^{j},
\qquad j=0,1,2,\ldots.
```

For integers $`j\ge i\ge0`$, each difference of powers is at most $`(j-i)(1-r_{n,k})`$ by telescoping. Thus the entire correlation has a modulus in physical time:

```math
0\le C_n(i/n)-C_n(j/n)
\le \left(\sum_{k=1}^{n}\frac{2^{-k}}{k}\right)\frac{j-i}{n}
\le \frac{j-i}{n}.
```

Also $`0\le C_n(j/n)\le1`$. This is the time-only analogue of the two features of the assessment's equation (11): bounded values and a common continuity modulus on compact sets. The model gives both estimates on every nonnegative grid time, even though the published Yang–Mills estimate is stated for each fixed compact set of distinct-point configurations. [Assessment, equation (11)](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=7)

To see what survives refinement, extend the finite curves between grid times by the real powers $`r_{n,k}^{nt}`$. Their energies $`E_{n,k}=-n\log r_{n,k}`$ satisfy

```math
\frac{1}{k}\le E_{n,k}\le\frac{1}{k}+\frac{1}{k(nk-1)}.
```

On a fixed physical window $`0\le t\le T`$, the error from retaining the finite energies is at most $`T/(n-1)`$, using the unit Lipschitz bound of the exponential on nonnegative arguments. The discarded weight is at most $`2^{-n}`$. This gives a window bound $`T/(n-1)+2^{-n}`$ on the difference between the finite curve and $`C(t)=\sum_{k\ge1}2^{-k}e^{-t/k}`$. Taking grid times tending to fixed $`t`$ and $`s`$ transfers the boundedness and Lipschitz modulus to $`C`$. The error bound exhibits its dependence on $`T`$.

## The long-time estimate fails

At fixed physical time $`t=12`$, the $`k=3`$ term alone exceeds the benchmark $`2^{-12}=1/4096`$ at $`n=4,8,16,32`$. At $`n=16`$ the full value lies strictly between $`1/100`$ and $`1/50`$, so it is over $`40`$ times the benchmark. Those are exact inequalities. The benchmark uses prefactor one and rate $`\log 2`$ from Cycle 2.

The finite comparison rules out that particular benchmark. The limiting curve also defeats every strictly positive rate with any finite prefactor, since for any proposed $`\Delta>0`$ there is a $`k`$ with $`1/k<\Delta`$ and $`C(t)\ge 2^{-k}e^{-t/k}`$. The factor $`e^{(\Delta-1/k)t}`$ in the ratio grows without bound. The low-energy modes that cause the failure are present in one fixed probe.

The script checks the compact modulus at six grid positions per spacing, the exact slope of the first physical interval, and both failure controls. It rejects a planted modulus with half the allowed slope, and it rejects upgrading the compact estimate to the unit-prefactor exponential. The observed compact estimate holds on all the tested spacings $`n=2,4,8,16,32`$. Run `python -B continuum_window.py`.

**Failed inference.** The attempt to turn a surviving compact modulus into a positive physical decay rate fails even with bounded, nonnegative correlations and convergence uniform on every fixed time window. The missing information is control of amplitudes at long time in the reconstructed phase. Continuity of the correlations supplies different information.

**Proposed Cycle 4.** Choose one phase-centered family of reflected, time-translated correlations built from the assessed local field labels. Trace a stated estimate back through its smeared observable, constants and volume dependence. If the source supplies compact-window control alone, record exactly which inequality would have to be added and test its quantifiers on the transfer model.
