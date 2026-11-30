# Cycle 2. From a correlation bound to physical time

30 November 2026. [Research map](research-map.md) · [Source audit](sources.md) · [Exact unit check](physical_time.py)

**Classification: computation and conditional reasoning.** The source supplies a local continuity estimate for Yang–Mills correlations. The computation checks units in a transfer model. A Yang–Mills decay estimate remains to be established.

## What the committee assessed

The 10 November validation, based on the Lean submission dated 28 October, concludes that a relativistic theory “satisfying the Wightman axioms can be constructed” as a scaling limit of the Wilson lattice theory. It adds, “It does not prove that the infinite-volume limit is unique or that there is a mass gap.” The working group reviewed the definitions, used independently written adapters and a comparator against fixed statements, and traced the lattice-to-continuum construction through reconstruction. The assessment leaves the mass gap, uniqueness of the infinite-volume limit across subsequences and agreement among the reconstructed component theories open. On 25 November the committee released the remaining OpenAI materials it held and marked each item unassessed. It separately said that it had received submissions from other authors and would decide which it had time to review. [Committee validation, pp. 1 and 14](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf) · [Committee update](https://www.kitp.ucsb.edu/statement-by-the-yangmills-working-group)

## A published estimate and its units

In §5, equation (11) of the assessment, first remove the lattice spacing at fixed physical box side $`L_p`$. Denote the resulting correlation kernel for a fixed list $`v`$ of local field labels by $`S_p(v;x)`$, where $`x`$ is an ordered configuration of distinct insertion points. Fix a compact set $`K`$ of such configurations. For sufficiently large volume indices $`p`$, the assessment records bounds of the form

```math
|S_p(v;x)|\le M_K,\qquad
|S_p(v;x)-S_p(v;y)|\le\omega_K(|x-y|),
\qquad x,y\in K,
```

with $`\omega_K(r)\to0`$ as $`r\downarrow0`$. The constants may depend on $`K`$ and the label list. This controls changes when the insertion points move nearby in physical space and Euclidean time, uniformly in sufficiently large boxes for this fixed $`K`$. The assessment uses it for compactness, selecting one volume subsequence for all correlations. The extracted correlations are subsequently decomposed into components before Wightman reconstruction. [Committee validation, §§5 and 6.1](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=7)

Here is the units conversion for this estimate. Move one insertion along Euclidean time by $`t`$, with the other insertions fixed, and choose a compact interval of such configurations in $`K`$, away from collisions. Sampling the **continuum kernel** at times $`t=a\ell`$ and $`t'=a\ell'`$ on a grid with spacing $`a`$ gives

```math
|S_p(v;x(a\ell))-S_p(v;x(a\ell'))|
\le\omega_K(a|\ell-\ell'|).
```

The factor $`a`$ converts a step difference to a physical time difference. This is a change of variables after the fixed-volume continuum limit. Equation (11) itself supplies neither a bound for lattice approximants nor a decreasing envelope as the time separation increases. In particular, enlarging $`K`$ may change its constants.

## What would detect slow modes

Work in one reconstructed infinite-volume vacuum phase $`\xi`$ for the gauge group under consideration. Start with states from smeared gauge-invariant field polynomials at positive Euclidean times. Use the span that is dense in the reconstructed sector, and project off the zero-energy subspace. In a sector with a unique vacuum this just means centering against the vacuum. The projected states must be dense in the orthogonal complement of the zero-energy subspace. For each such state $`v`$, consider its own reflected, time-translated correlation with itself, which has a nonnegative spectral measure for the reconstructed Hamiltonian $`H_\xi`$.

The target is one physical rate $`\Delta>0`$ for this whole dense class, with finite constants $`A_v`$ and thresholds $`t_v`$ that may vary with the state:

```math
0\le C_v(t)=\langle v,e^{-tH_\xi}v\rangle
\le A_v e^{-\Delta t} \qquad (t\ge t_v).
```

For a cutoff route, one sufficient form would be $`C_{a,L,v}(\ell)\le A_v e^{-\Delta a\ell}`$ on admissible time intervals that eventually contain each fixed physical $`t\ge t_v`$. Both $`A_v`$ and $`\Delta`$ must survive removal of the spacing and the volume limit for the same phase. The cutoff states must converge in the needed reflected correlations, including their vacuum subtraction. A bound for a mixed state requires a separate step to control the corresponding centered correlations in the phase used. On a time-periodic box the admissible time interval may be restricted to stay away from wraparound.

The order of limits is to take $`a\to0`$ holding $`L`$ and $`t`$ fixed with $`\ell`$ chosen so that $`a\ell\to t`$, then let $`L\to\infty`$ along the selected subsequence with $`t`$ fixed, obtaining the chosen phase by a justified procedure. The resulting estimate must hold for arbitrarily large $`t`$. A direct estimate on the reconstructed phase would also meet the target. A rate that tends to zero with either cutoff cannot supply this conclusion.

For the conditional spectral argument, if a state puts positive spectral weight on $`[0,\varepsilon]`$ with $`0<\varepsilon<\Delta`$, that part contributes at least its weight times $`e^{-\varepsilon t}`$. No finite $`A_v`$ can then satisfy the target at all sufficiently large times. The corresponding spectral projection is bounded, so vanishing on a dense class would give vanishing on the whole positive-energy sector. An estimate for a single observable can miss a slow mode.

## Small exact check and failed control

For the one-mode transfer coefficient $`q`$ at spacing $`a=1/n`$, physical unit time is $`n`$ steps, with attenuation $`q^n`$. The benchmark physical rate $`\log 2`$ at unit time is therefore $`q^n\le 1/2`$ for a mode of unit norm. This benchmark is a diagnostic, with no proposed value for a Yang–Mills mass.

With $`n=4`$ and $`q=3/4`$, the unit-time value $`81/256`$ is below $`1/2`$. The planted mistake uses one lattice step at the same physical time and returns $`3/4`$, which is above $`1/2`$. A coefficient $`q=1-1/n^2`$ has positive lattice decay at every tested spacing yet fails the physical benchmark for each of $`n=2,4,8,16`$. The exact script also checks time-grid rounding without floating-point arithmetic. Run `python -B physical_time.py`.

**Next test.** Apply the compact-set continuity estimate and the proposed long-time replacement to the same transfer correlations. Check whether the compact estimate survives refinement in a model whose positive physical energies accumulate at zero.
