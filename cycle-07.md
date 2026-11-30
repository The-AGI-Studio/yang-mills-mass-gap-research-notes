# Cycle 7. Can short-time measurements miss slow decay?

30 November 2026. [Transfer tower](cycle-03.md) · [Late-time ratio](cycle-05.md) · [Exact check](local_walk.py)

**Classification: model conjecture, conditional reasoning and computation.**

## Model conjecture

For either transfer family below, take any finite integer time horizon and any positive tolerance. A single positive slow-sector weight, held fixed through refinement, can make a normalized centered probe agree with the fast probe within that tolerance on the whole window, in both correlations and one-unit ratios. For this same probe, after taking the refinement limit at each fixed time, the late-time ratio across any fixed positive integer block tends to one. The probe may depend on the horizon and the tolerance. The conjecture concerns these two models.

## Matched probes in two exact models

Use an orthogonal fast and slow sector. Write $`b^t`$ for the fast correlation, with $`0<b<1`$, and $`B(t)`$ for the normalized slow correlation. Squared norm $`\varepsilon`$ in the slow sector gives

```math
C_\varepsilon(t)=(1-\varepsilon)b^t+\varepsilon B(t).
```

For $`0\le B(t)\le1`$ the deviation of the mixed correlation from the fast one is at most $`\varepsilon`$. For integer $`0\le t\le T`$,

```math
\left|\frac{C_\varepsilon(t+1)}{C_\varepsilon(t)}-b\right|
\le \frac{\varepsilon}{(1-\varepsilon)b^T}.
```

This uses the difference $`\varepsilon[B(t+1)-bB(t)]`$ in the numerator. The denominator bound explains why the finite-window comparison says less as the horizon grows. In the calculation we use $`T=4`$, $`b\ge1/4`$ and $`\varepsilon=1/65536`$. The resulting error bound for the early ratios is $`256/65535<1/200`$.

**Transfer tower.** At spacing $`1/n`$ use the Cycle 3 signal normalized by its value $`1-2^{-n}`$ at zero. Add an orthogonal copy of the fastest mode in the excitation space, with the same vacuum. Its physical one-unit factor is $`b=(1-1/n)^n`$. At each fixed physical integer $`t`$, refinement gives fast correlation $`e^{-t}`$ and slow correlation

```math
B(t)=\sum_{k\ge1}2^{-k}e^{-t/k}.
```

The limit follows term by term with summable weights, since each transfer factor is at most one. The positive weights of this limiting measure reach transfer factors arbitrarily near one. The mixed one-unit ratios are nondecreasing by spectral log convexity and at most one. If their limit were $`q<1`$, iterating the ratio bound would give $`C_\varepsilon(t)\le q^t`$. A mode with factor $`e^{-1/k}>q`$ and weight $`\varepsilon 2^{-k}>0`$ would exceed this bound at sufficiently large $`t`$.

**Lazy periodic walk.** On a ring of $`L`$ sites the transfer stays in place with probability $`1/2`$ and moves one site in either direction with probability $`1/4`$. On the product with a symmetric two-state chain that stays with probability $`5/8`$, the centered coin probe has factor $`b=1/4`$. The centered site probe lives in the walk coordinate and is orthogonal to the coin probe. Its correlation is

```math
B_L(t)=\frac{P_L^t(0,0)-1/L}{1-1/L}.
```

This is a spatial transition operator. If $`t<L`$, no nonzero displacement in $`t`$ steps can be a multiple of $`L`$. A lazy step counts the successes of two fair coin tosses minus one, so the return probability is the central binomial probability. Taking $`L`$ to infinity at fixed $`t`$ removes the centering term and gives

```math
B(t)=\frac{\binom{2t}{t}}{4^t},
\qquad
\frac{B(t+1)}{B(t)}=\frac{2t+1}{2t+2}.
```

The pure walk ratio tends to one. Also, $`B(t)\ge1/(2t+1)`$ because the central binomial coefficient is the largest of $`2t+1`$ coefficients that sum to $`4^t`$. The fast term therefore becomes negligible relative to the walk term. In both limit calculations, the ratio across an integer block is a finite product of consecutive one-unit ratios. The limit order here is fixed-time refinement followed by large time.

## Exact checks and failing control

For every row, exact fractions agree with the fast correlations to within $`1/65536`$ at integer times $`0`$ through $`5`$. Each one-unit ratio at times $`0`$ through $`4`$ differs from its fast control by less than $`1/200`$ and passes the proposed factor $`3/4`$. The fast-only controls have constant ratios below $`3/4`$ at every time. The same threshold fails at the later times for the mixed probes.

| Model | Late physical time | Mixed ratio, strict interval |
| --- | ---: | ---: |
| Transfer tower, spacing 1/8 | 32 | 0.849 to 0.850 |
| Lazy ring, 65 sites | 16 | 0.966 to 0.967 |
| Lazy ring, 129 sites | 16 | 0.968 to 0.969 |
| Lazy ring, 257 sites | 16 | 0.969 to 0.970 |
| Infinite lazy walk | 16 | 0.970 to 0.971 |

The ring computation independently counts the weighted paths by a spatial recurrence. It matches the uncentered binomial probabilities at all 18 checked times on each ring. For the pure infinite walk at time 16 the exact one-unit ratio is $`33/34`$. Run the check with `python -B local_walk.py`.
