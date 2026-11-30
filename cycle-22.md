# Cycle 22. Local plaquettes under torus tuning

We tested whether the loss of exponential decay seen for winding loops also appears when we measure individual squares in the model torus. It did, although the error shrank like an inverse square, and a matched measurement using differences of adjacent squares gave zero covariance. This result concerns a two-dimensional gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation.** [Winding-loop test](cycle-20.md) · [Exact plaquette calculation](plaquette_tuning.py)

## Two local observables

The committee describes renormalized local observables corresponding to gauge-invariant curvature polynomials and their covariant derivatives. This cycle moves from winding loops to fixed-size gauge-invariant observables in the same finite $`\mathbb{Z}_2`$ model. A plaquette sign depends on four nearby links. [Committee assessment, Sections 2–3](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=3)

On the torus with $`N`$ plaquettes, the signs $`P_i`$ have the law of independent signs of mean $`b`$ conditioned on their total product being $`+1`$. The law is invariant under arbitrary permutations of the plaquettes. Multiplying by the indicator of the product constraint gives the means and covariance for distinct $`i,j`$

```math
\mathrm{E}(P_i)=\frac{b+b^{N-1}}{1+b^N},\qquad
\mathrm{E}(P_iP_j)=\frac{b^2+b^{N-2}}{1+b^N},\qquad
K_N(b)=\mathrm{Cov}(P_i,P_j)=\frac{b^{N-2}(1-b^2)^2}{(1+b^N)^2}.
```

The covariance depends on total area, with the same value for any distinct pair on a given torus. At the two fixed strengths $`b=1/4`$ and $`b=1/2`$, each covariance is nonnegative and both are bounded by $`2^{-(N-2)}`$. Their absolute difference therefore satisfies the same bound.

## Finite-size tuning and a matched control

Take the family from Cycle 20 with width three and length $`2d`$, where $`d\ge2`$. Place the measurements $`d`$ layers apart so that $`N=6d`$. With baseline $`b=1/4`$ and tuned mean $`b_N=1-1/N`$, the signed error satisfies

```math
\frac{1}{32N^2}\le K_N(b_N)-K_N(1/4)\le\frac{4}{N^2}.
```

Bernoulli's inequality gives $`b_N^{N/2}\ge1/2`$, hence $`b_N^{N-2}\ge1/4`$. Also $`1/N\le1-b_N^2\le2/N`$ and $`1\le(1+b_N^N)^2\le4`$. These give a tuned covariance between $`1/(16N^2)`$ and $`4/N^2`$. The baseline is at most $`4^{-(N-2)}\le1/(32N^2)`$ for $`N\ge12`$. The last inequality holds at $`N=12`$ and persists because $`4N^2\ge(N+1)^2`$. Thus the error vanishes, with a polynomial lower bound along increasing separation that exceeds any fixed exponential envelope eventually.

For the matched control, use $`P_i-P_{i'}`$ and $`P_j-P_{j'}`$, with adjacent plaquettes in each pair and four distinct plaquettes in total. Each observable has positive variance for $`0\le b<1`$ on these tori. Their covariance is $`K_N-K_N-K_N+K_N=0`$ at all strengths, because all four cross terms use distinct plaquettes. That cancellation holds at the same coupling and separations where individual plaquettes give the polynomial error.

At $`N=12`$ the change from $`1/4`$ to $`1/2`$ gave an error about $`0.000548`$. The tuned change to $`11/12`$ gave about $`0.005846`$, exceeding the fixed-strength envelope $`1/1024`$. The exact script checked 108 pair covariances across six tori and three strengths, zero covariance for the two plaquette differences in all 18 cases, and the two polynomial bounds at six tuned separations. Run `python -B plaquette_tuning.py`. Add `--expect-tuned-exponential` to require the fixed-strength bound and reproduce the tuned failure at $`N=12`$.
