# Cycle 8. Two fast-looking probes can hide a slow mode

We tested whether two measurements in a model could each appear to decay fast while their difference revealed slow decay. Both measurements passed the decay check on their own, and their difference failed it. This model shows why separate measurements can miss a slow mode, while the real Yang–Mills mass gap remains open.

30 November 2026. **Classification: model computation, conditional reasoning and source analysis.** [Cycle 7](cycle-07.md) · [Exact check](mixed_probes.py)

## A test for the whole span

In one vacuum phase, let $`T`$ be the positive transfer operator for a fixed physical time block. For centered probe states $`u_i`$, form the matrix of all pairings $`A_{ij}(t)=\langle u_i,T^tu_j\rangle`$, where $`t`$ counts blocks. On their span, contraction by a factor $`q<1`$ at block $`t`$ means

```math
A(t+1)\preceq qA(t).
```

Here the order means that $`qA(t)-A(t+1)`$ has a nonnegative quadratic form for every vector of coefficients. This includes off-diagonal pairings. Equivalently, test every linear combination, with the same factor. A comparison that controls each probe separately establishes only the diagonal tests.

## Same diagonals, different outcomes

Use orthogonal fast and slow states $`f,s`$ with one-block factors $`1/4`$ and $`7/8`$. The probes are $`u_\pm=(\sqrt{15}f\pm s)/4`$. Both have unit norm. At block zero, $`A(0)`$ has diagonal $`1`$ and off-diagonal $`7/8`$. At block one, $`A(1)`$ has diagonal $`37/128`$ and off-diagonal $`23/128`$. Each probe passes the proposed factor $`3/4`$ at this first step.

Their sum has ratio $`1/4`$ and their difference has ratio $`7/8`$. With $`q=3/4`$, the entries of the test matrix are

```math
qA(0)-A(1)=\frac{1}{128}
\begin{pmatrix}59&61\\61&59\end{pmatrix}.
```

The determinant is $`-15/1024`$. Coefficients $`(1,-1)`$ give the quadratic form $`-1/32`$. This is the failing control for inferring contraction on a span from its diagonal. A comparison model with both transfer factors set to $`37/128`$ has the same $`A(0)`$ and the same diagonals at block one. Its full comparison passes. Run the exact calculation with `python -B mixed_probes.py`.

## What published estimates control

**The construction under study.** Equation (11) of the 10 November committee assessment gives the following bounds for fixed local labels $`v`$ and a fixed compact set $`K`$ of distinct insertion configurations:

```math
\sup_{p\ge p_0(K)}\sup_{x\in K}|S_p(v;x)|\le M_K,
\qquad
|S_p(v;x)-S_p(v;y)|\le\omega_K(|x-y|).
```

The second bound applies for $`p\ge p_0(K)`$ and $`x,y\in K`$, with $`\omega_K(r)\to0`$ as $`r\downarrow0`$. The assessment says, “Both bounds hold in fixed boxes uniformly in the volume.” Label lists can include different labels, and equation (10) gives a common selected subsequence for all finite lists. These bounds concern the kernels after the fixed-volume ultraviolet limit and before the phase decomposition. They give size and continuity over a compact set. A comparison of two transfer blocks on phase-centered smeared words would also need a common physical-time rate, including after passage to the component and for cross terms of arbitrary words on a dense span. The assessment lists a uniform mass gap as open in section 8. [Committee assessment, equations (10)–(11) and section 8](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=7)

**A published lattice comparison.** Corollary 1.6 of Hao Shen, Rongchan Zhu and Xiangchan Zhu gives exponential covariance decay for two smooth cylinder functions with disjoint edge supports. Its exponential factor is $`e^{-c_N d(\Lambda_f,\Lambda_g)}`$, with constants and support norms specified in the corollary. This really controls mixed correlations at arbitrary lattice separations in the stated strong-coupling regime for $`SO(N)`$ or $`SU(N)`$. An application to the reconstructed continuum phase would need control along its tuned ultraviolet trajectory. For lattice spacing $`a`$, a separation of $`D`$ lattice units represents physical distance $`aD`$, so a common physical rate requires control of the decay constant divided by $`a`$ and of the prefactors for the renormalized observables. The corollary is a result at fixed lattice spacing. [Published article, Corollary 1.6, p. 812](https://par.nsf.gov/servlets/purl/10414482#page=8) · [Author copy, Corollary 1.6](https://arxiv.org/pdf/2204.12737#page=7)
