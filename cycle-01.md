# Cycle 1. What a lattice gap must control

30 November 2026. [Problem and sources](research-map.md)

## Three approaches in order

| Rank and idea | Barrier and reason to investigate | First small step | Observation that ends this version of the approach |
| --- | --- | --- | --- |
| **1. Physical Euclidean-time estimates for the constructed theory.** Track the continuum limits of centered correlations of gauge-invariant fields and try to bound their transfer spectra in physical units. | An estimate must survive ultraviolet removal and passage to the relevant infinite-volume phase. It must also control a dense set of states. The assessment identifies the reconstructed translations and the dense span of smeared-field words on the vacuum for a selected phase. The estimate proposed here would have to control correlations on that phase’s centered states. [Committee assessment](https://www.kitp.ucsb.edu/statement-by-the-yangmills-working-group) | Work an exact transfer model with the same cutoff sequence for a decaying control and a collapsing-gap case. Identify the needed rate and test what happens when an observable misses slow modes. | A reconstructed vacuum-sector observable with positive spectral weight arbitrarily near zero would rule out a positive gap in that sector. A candidate estimate that degenerates in physical units rejects that estimate as a route to the gap. |
| **2. One-block contraction along the continuum trajectory.** Seek a uniform mixing estimate for gauge-invariant boundary data across blocks of fixed physical size. | Strong-coupling methods start at small inverse coupling. The weak-coupling trajectory requires new estimates on rescaled blocks, including exceptional boundary data, plus control of the observables used in reconstruction. A genuine contraction at fixed physical block size could be iterated in physical distance. [Lattice loop-equation bounds](https://arxiv.org/abs/2505.16585) · [Conditional one-cube preprint](https://hexagonmath.org/2610.00341v7) | Take one proposed block inequality and write its quantifiers, boundary norm, coupling domain and block size in physical units. Record which hypotheses have source support. | An admissible sequence of boundaries with normalized influence tending to one at the chosen block size kills that uniform contraction in the stated norm. |
| **3. Stochastic quantization with a physical-time bridge.** Use a gauge-covariant dynamics to control a stationary field law, then test estimates for the actual Euclidean-time correlators. | Needs global control and an identified four-dimensional law, plus a comparison that turns information about sampling time into physical-time bounds. Lower-dimensional invariant laws offer an exact place to test such a comparison. [2D invariant law](https://arxiv.org/abs/2302.12160) · [3D local dynamics](https://arxiv.org/abs/2201.03487) | In a regulated solvable Gaussian model, calculate the sampling relaxation spectrum and the physical-time correlation spectrum from their definitions under the same covariance. | Two dynamics with the same stationary law and arbitrarily different relaxation rates kill any implication that uses only the numerical sampling gap with no control of the dynamics or of physical translations. |

## Exact calculation on line 1

**Classification: computation and explanatory derivation.** This is a diagonal transfer model with no gauge variables. It has no proof-assistant certificate or independent review.

Take inverse lattice spacing $`n \ge 2`$ and a Hilbert space with orthonormal vacuum $`\Omega`$ and modes $`e_1,\ldots,e_n`$. Let the positive transfer matrix have eigenvalue $`1`$ on $`\Omega`$ and eigenvalue $`r_{n,k}=1-1/(nk)`$ on $`e_k`$. The physical spacing is $`a_n=1/n`$. For a centered state $`v`$, its Euclidean correlation at integer physical time $`t\ge 0`$ is the matrix element $`\langle v,T_n^{nt}v\rangle`$.

The vacuum-normalized physical energy of mode $`k`$ is

```math
E_{n,k}=-n\log(1-1/(nk)).
```

It decreases as $`k`$ increases, so the smallest positive energy is $`m_n=E_{n,n}`$. The elementary inequality $`x\le-\log(1-x)\le x/(1-x)`$ for $`0\le x<1`$ gives

```math
\frac{1}{n}\le m_n\le \frac{n}{n^2-1}.
```

Every finite matrix has a positive gap. Its physical gap tends to zero. For fixed $`k`$, the same inequality gives $`E_{n,k}\to 1/k`$. The diagonal limit on the infinite mode space therefore has positive energies accumulating at zero and retains a one-dimensional vacuum eigenspace.

The state $`e_1`$ gives a clean control. Its correlation is $`(1-1/n)^{nt}`$ and converges to $`e^{-t}`$. At the same times the state $`e_n`$ gives $`(1-1/n^2)^{nt}`$, which tends to $`1`$. This second state changes with the regulator. A fixed probe in the limiting space gives an independent check of the slow spectrum. Take the vector whose component on $`e_k`$ has squared modulus $`2^{-k}`$ and truncate at $`n`$. The finite correlations and their limit are

```math
C_n(t)=\sum_{k=1}^{n} 2^{-k}(1-1/(nk))^{nt},
\qquad
C(t)=\sum_{k=1}^{\infty} 2^{-k}e^{-t/k}.
```

The second identity follows by dominated convergence with weights $`2^{-k}`$. For any proposed positive rate $`\delta`$, choose $`k`$ with $`1/k<\delta`$. The single term $`2^{-k}e^{-t/k}`$ then eventually exceeds $`A e^{-\delta t}`$ for every finite prefactor $`A`$. This probe detects energies that the clean control misses.

### Exact arithmetic checks

The script uses rational powers and fractions. For $`n=2,4,8,16,32`$, it checks the spectral ordering and physical-energy bounds, a decaying control at times $`1,2,4`$, and rejection of a proposed $`2^{-t}`$ bound by the slow mode at time $`4`$. It also checks that one fixed tower component alone exceeds $`2^{-12}`$ at time $`12`$ for $`n=4,8,16,32`$. The example below is the matched pair at $`n=2`$ and $`t=4`$.

| Probe | Exact correlation | Comparison with $`2^{-4}=1/16`$ |
| --- | ---: | --- |
| Mode $`e_1`$ | $`1/256`$ | Below |
| Mode $`e_2`$ | $`6561/65536`$ | Above |

Run `python -B transfer_gap.py` to reproduce the checked values and the failed inference.

## What the failed inference asks us to check next

**Failed attempt.** A positive gap for every regulated matrix, together with fast decay for one observable, was tested as evidence for a positive continuum gap. The toy model satisfies both premises and has arbitrarily small positive continuum energies.

**Conditional research target.** For each state in a dense linear class of centered states in the chosen reconstructed sector, obtain a Euclidean-time estimate at times $`t`$ with a common physical rate $`\delta>0`$ and a state-dependent finite prefactor. Equivalently, for a cutoff transfer-matrix strategy aim for decay of order $`e^{-\delta a\ell}`$ at time step $`\ell`$, with prefactors that allow passage to the normalized continuum states. One can also seek the estimate directly in the limit. The spectral-measure argument is that any mass of a centered state’s nonnegative spectral measure on $`[0,\varepsilon]`$ for $`\varepsilon<\delta`$ would contribute at least that mass times $`e^{-\varepsilon t}`$, contradicting the bound. Density is what extends a statement about probes to the relevant sector. This cycle did not derive a bound for any Yang–Mills correlator.

**Next cycle.** Read the checked construction’s precise time-translation, vacuum-sector and dense-state definitions. Identify a candidate class of centered polynomial states, its cutoff approximants and an estimate that could transfer to their continuum correlations. Start with one published correlator bound and check its constants after converting to physical units.
