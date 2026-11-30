# Cycle 30. Test uniform decay in the wider slab

We tested whether correlations in the two-cube-wide slab model still decay when the slab grows and the local parameter gets close to one. The three-layer calculation gives a common decay rate, and removing the weights on the cross-section faces makes the tuned error stay large. This result concerns a lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation and analytic estimate.** [Wider slab and transfer weights](cycle-28.md) · [Exact checks](wide_slab_blocks.py)

## One reference path for every pair of states

Keep the open $`2\times1\times L`$ slab and the four cross-section states from Cycle 28. Write $`0=(+,+)`$, $`H_t=(1+bt_1)(1+bt_2)`$ and $`r=(1-b)/(1+b)`$ for $`0\le b<1`$. The transfer entry is $`A_{s,t}=H_t K(s,t)`$, with $`K(s,t)`$ given by these three values when zero, one or two signs change.

```math
K_0=1+2b^4+b^6,\qquad K_1=1-b^6,\qquad K_2=1-2b^4+b^6.
```

They satisfy $`0<K_2\le K_1\le K_0`$. In particular $`K_2=(1-b^2)(1+b^2-b^4)`$. The identity

```math
(1+b)K_2-(1-b)K_0=2b(1-b^3)^2
```

gives $`rK_0\le K_2`$. Also $`H_u/H_0\le r`$ whenever $`u\ne0`$.

For fixed start and end states $`s,t`$, use the path with two intermediate all-positive states as a reference, $`R_{s,t}=A_{s,0}A_{0,0}A_{0,t}`$. The ratio of the path through $`u,v`$ to that reference is

```math
\frac{H_uH_v}{H_0^2}\frac{K(s,u)}{K(s,0)}\frac{K(u,v)}{K_0}\frac{K(v,t)}{K(0,t)}.
```

The middle kernel ratio is at most one. If $`u=0`$, the first kernel ratio and the factor $`H_u/H_0`$ are both one. Otherwise their product is at most $`rK_0/K_2\le1`$. The same reasoning applies to $`v`$ on the right. Every path has weight at most the reference and the reference itself is a path. Summing the sixteen paths gives

```math
R_{s,t}\le(A^3)_{s,t}\le16R_{s,t}.
```

The exact checks cover 1,792 path comparisons and 112 block entries at seven rational couplings, including $`b=0.999999`$. Trying the same comparison with only one intermediate all-positive state at $`b=2000/2001`$ gave a two-layer ratio about $`445.33`$, above $`16`$. The successful comparison uses three layers.

## A common rate with arbitrary end weights

Consider a three-layer step conditioned on the weights farther to the right. Write $`h_t`$ for the nonnegative remaining weight from state $`t`$. The forward conditional transition has entries proportional to $`(A^3)_{s,t}h_t`$ in row $`s`$. The block bound makes every row dominate $`1/16`$ times the same probability distribution, namely the one proportional to $`A_{0,t}h_t`$. This applies to any nonnegative end weights with at least one positive entry at each end.

Two different initial distributions therefore get closer by a factor at most $`15/16`$ in total variation per three-layer step. Indeed each row includes the same probability mass $`1/16`$, and the remaining normalized transition cannot increase total variation. The one or two leftover layers also cannot increase it. For two sign observables separated by $`d`$ layers, the two conditional means of the later sign, given opposite signs of the earlier one, differ by at most $`2(15/16)^{\lfloor d/3\rfloor}`$. Their covariance is that mean difference times $`2p(1-p)`$, where $`p`$ is the probability the earlier sign is positive. It follows that the magnitude of the covariance is at most $`(15/16)^{\lfloor d/3\rfloor}`$.

The absolute change between the covariances at two couplings is then at most $`2(15/16)^{\lfloor d/3\rfloor}`$. This rate is uniform in the slab length, end weights and $`b`$, including the volume tuning. This is a separate estimate from the tighter envelope tested in Cycle 28. It controls plaquette separation in lattice layers for the stated slab. The all-length argument awaits independent review.

## Removing the cross-section weights

Use free ends in both models and keep the same longitudinal kernel. Set every cross-section weight $`H_t`$ to one in the control. Each row of $`K`$ sums to $`4`$, so the chain starts uniformly and uses $`K/4`$ as its transition. The expected first sign after a step is the current first sign times $`b^4`$, by summing the four possibilities. Its mean is zero and its covariance at separation $`d`$ is $`b^{4d}`$.

Set $`d=\lfloor L/2\rfloor`$ and $`b_L=1-1/(9L+2)`$. Bernoulli's inequality gives $`b_L^{4d}\ge1-4d/(9L+2)>7/9`$. The $`b=1/4`$ covariance is $`256^{-d}`$, so the change exceeds $`3/4`$ for $`L\ge2`$ even as $`d`$ grows. At length $`96`$ and separation $`48`$, the control gives about $`0.801046`$ against the weighted envelope $`0.712148`$. The longitudinal cube constraints are shared by the two models. The cross-section face weights distinguish them.

Run `python -B wide_slab_blocks.py` to repeat the path checks, the two-layer comparison, the field-free row identities and 24 weighted covariance comparisons. Add `--expect-field-free-decay` to reproduce the failed application of the decay bound to the control.
