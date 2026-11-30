# Cycle 5. A late-time ratio test for a common gap

30 November 2026. [Cycle 4 trace estimate](cycle-04.md) · [Exact check](late_time_ratio.py)

**Classification: conjecture, conditional reasoning and computation.** The conjecture concerns the reconstructed Yang–Mills phase. Its transfer-model test is a separate calculation.

## Conjecture

Fix a compact simple gauge group and the selected reconstructed vacuum phase from the assessed construction. Let $`H`$ be its nonnegative physical Hamiltonian and let $`D`$ be the projection of the chosen positive-time polynomial span onto the positive-energy subspace. The spectral criterion below assumes that $`D`$ is dense in that subspace. The committee describes the reconstructed field-word domain, and spanning the positive-energy subspace by the trace probes alone remains unverified. [Committee assessment, pp. 31–33](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=31)

**Conjecture (one common late-time ratio bound).** There are a physical time increment $`\tau>0`$ and a number $`0<q<1`$ such that, for every nonzero $`v\in D`$,

```math
\liminf_{t\to\infty}\frac{C_v(t+\tau)}{C_v(t)}\le q,
\qquad C_v(t)=\langle v,e^{-tH}v\rangle .
```

The same $`\tau`$ and $`q`$ must work across states in this phase. They may depend on the gauge group. Each state can be tested at its own arbitrarily late times. More precisely, for any $`\varepsilon>0`$, the ratio must be at most $`q+\varepsilon`$ at arbitrarily late times. The bound concerns the reconstructed phase after removing the cutoffs. A route through the lattice would need to justify passage at each fixed physical $`t`$ and $`t+\tau`$, including convergence to the same phase and the needed centering. Taking the late-time limit with a cutoff still in place gives a different test.

This condition gives up a uniform onset time, an amplitude prefactor and a separate bound at every cutoff. Within this class of positive spectral correlations it is equivalent to a gap once density is established. That is the sense in which it is a minimal uniform estimate here.

## Why a late-time ratio can detect the bottom of a spectrum

For a fixed nonzero state $`v`$, let $`\mu_v`$ be its positive finite spectral measure and let $`m_v`$ be the infimum of its support. The denominator is positive at every finite time. The ratio is the average of $`e^{-\tau E}`$ with weight $`e^{-tE}`$ against $`\mu_v`$ and normalization $`C_v(t)`$. It is at most $`e^{-\tau m_v}`$.

For any $`\eta>0`$, the measure of $`[m_v,m_v+\eta/2]`$ is positive. The normalized weight of $`[m_v+\eta,\infty)`$ is bounded above by

```math
\frac{\mu_v([m_v+\eta,\infty))}
{\mu_v([m_v,m_v+\eta/2])}\,e^{-t\eta/2}.
```

The contribution therefore concentrates arbitrarily close to $`m_v`$ as $`t`$ increases. The ratio tends to $`e^{-\tau m_v}`$. The conjectured bound would force $`m_v\ge-\log q/\tau`$ for each $`v\in D`$. The spectral projection below that positive threshold is bounded, so vanishing on the dense class would make it vanish on the entire positive-energy subspace. In the other direction, a gap $`\Delta>0`$ would give the ratio bound with $`q=e^{-\tau\Delta}`$. This explains the criterion. It does not supply its Yang–Mills estimate.

## Test in the exact model

Set $`\tau=1`$ and $`q=3/4`$ for the model only. Compare the fast mode alone with the fixed probe from Cycle 3, whose squared components are $`2^{-k}`$. Use $`n=4,8,16`$ and physical times $`0,8,16,32`$. The fast-only ratio is below $`1/2`$ for every tested spacing. All three fixed-probe ratios at time zero are below $`3/4`$. All three exceed $`3/4`$ by time $`32`$. At $`n=16`$, the late ratio is between $`869/1000`$ inclusive and $`870/1000`$ exclusive, with both comparisons made in exact rational arithmetic.

The finite-cutoff signal has largest transfer eigenvalue $`r_{n,n}`$ among its visible modes. Its late one-unit ratio tends to $`r_{n,n}^n`$, which is at least $`1-1/n`$ by the elementary binomial inequality for $`(1-x)^n`$. Thus the limiting ratios at fixed cutoffs cannot give a common $`q<1`$ as the spacing decreases. In the continuum the same fixed probe has support at energies $`1/k`$, for every positive integer $`k`$, so $`m_v=0`$ and its late ratio tends to $`1`$. The transfer model fails the conjectured criterion while its fast-only control passes. Run `python -B late_time_ratio.py`.

## Proposed next question

For Cycle 6, look for a physical-time block inequality in the assessed reconstruction or on its lattice trajectory that remains strict for centered correlations. Test whether its author-stated constants control the Cycle 4 trace family at large separation after phase selection. Record the first unsupported step on the path from that family to a dense class.
