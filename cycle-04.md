# Cycle 4. The stress-tensor trace at short and long times

30 November 2026. [Cycle 3](cycle-03.md) · [Source audit](sources.md) · [Exact check](trace_window.py)

**Classification: computation and source analysis.** We follow one family of centered observables in the assessed construction and put a candidate long-time bound through an exact transfer-model control.

## A family in the selected vacuum phase

Use the selected component $`\xi_*`$ of the construction and its centered stress-tensor trace $`\Theta`$. The assessment defines $`\Theta`$ in equations (14) and (15) by subtracting the trace's one-point expectation **in that phase**. Its glossary describes the selected phase as having a one-dimensional ground-state subspace. [10 November committee assessment, §7.2](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=10) · [Selected phase, PDF page 27](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=27)

Take real smooth smearing functions $`f`$ with compact support in positive Euclidean time, bounded away from zero. In the reflection-positive reconstruction let $`v_f`$ be the state obtained from this smeared trace. Translate the positive-time factor by $`t`$ relative to the reflected copy. The family of tests is

```math
C_f(t)=\langle v_f,e^{-tH_{\xi_*}}v_f\rangle,\qquad t\ge 0.
```

The trace is phase-centered, so these states are orthogonal to the phase vacuum. Each $`C_f`$ has a nonnegative spectral measure. Its value at zero is the squared norm of the state $`v_f`$ in the reconstructed Hilbert space. Reflection enters the inner product used to compute that norm. These probes describe a trace channel. A bound for this family alone would still need a density or spectral-coverage argument for the full positive-energy sector.

## Where the published control ends

For the unsmeared centered trace at time separation $`r`$, write $`G_\Theta(r)=S^{\xi_*}_{\Theta,\Theta}(-re_0/2,re_0/2)`$. The assessment's Theorem 7.1 gives

```math
\lim_{r\downarrow0}r^8(\log(1/r))^2G_\Theta(r)
=3\dim_{\mathbb R}\mathfrak g/\pi^4.
```

This is a phase-specific short-distance law. Its limit takes $`r`$ to zero, and its constant measures a short-distance amplitude. It gives no rate as $`r`$ increases. Separately, equation (11) gives compact-set control of the finite-volume continuum kernels. To see where that control stops for our smearing test, let $`K_T`$ be the compact set of pairs of insertion points obtained from the support of $`f`$, its reflection and all shifts $`0\le t\le T`$. The reflected and translated supports stay separated. Applied to the fixed trace labels, the bound $`|S_p|\le M_{K_T}`$ therefore gives

```math
|D_{p,f}(t)|\le \|f\|_1^2 M_{K_T}
\quad(0\le t\le T,\ p\ge p_0(K_T)),
```

where $`D_{p,f}`$ denotes the reflected and translated smeared two-point kernel **before** selection of an infinite-volume component. The order is to remove the lattice cutoff at fixed physical volume, fix $`T`$, and use compactness in volume. The bound permits a new constant and volume threshold for each $`T`$. Passing each fixed window to a subsequential limit supplies no estimate on a late-time ratio. Even a bounded final-phase correlator gives only $`C_f(t+s)\le C_f(t)`$ by positivity. A factor strictly below one would need further input. [10 November committee assessment, §5, equation (11)](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=7)

The order of centering also matters. If a mixed state has two components with different trace expectations, subtracting the mixed expectation retains their variance as a time-independent term. The assessment reconstructs after phase decomposition. The source estimates considered here supply neither a way to pass a uniform contraction to the selected phase nor a contraction proved directly there.

## Exact check and failing control

Use the transfer eigenvalues from Cycle 1 and keep just two modes of a centered state: weight $`15/16`$ on mode $`1`$ and $`1/16`$ on mode $`n`$ at spacing $`1/n`$. For cutoff values $`n=4,8,16,32`$, compare the ratio over one physical unit at an early and a late time:

```math
R_n(t)=\frac{C_n(t+1)}{C_n(t)},\qquad
C_n(t)=\frac{15}{16}r_{n,1}^{nt}+\frac{1}{16}r_{n,n}^{nt}.
```

All four ratios at $`t=0`$ are below $`1/2`$. All four at $`t=12`$ exceed $`3/4`$. The clean comparison using the fast mode alone stays below $`1/2`$ at both times. The planted inference from early contraction to a uniform ratio therefore fails, without changing the physical block length or the cutoff between the early and late tests.

A second exact control illustrates the centering issue. Give two equal-weight phases vacuum means $`+1`$ and $`-1`$, with identical fluctuations on the fast mode at spacing $`1/4`$. At physical time $`1`$, the phase-centered correlation is $`81/256`$. Centering only by the mixed mean gives $`337/256`$. At every time the difference is exactly $`1`$, the variance of the phase means. This is a model control for the order of centering. It makes no assertion about trace means in the Yang–Mills construction. Run `python -B trace_window.py`.
