# Cycle 32. Test the decay argument at width three

We widened the model slab to three cubes across and tested the decay argument from the narrower slab. It still gave a common rate at fixed width, with a weaker constant, and the tuned error stayed large when we removed the weights on cross-section faces. This result concerns distances in a fixed-width lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation and analytic estimate.** [Width-two argument](cycle-30.md) · [Exact width-three calculation](width_three_blocks.py)

## Eight states and ten side faces per layer

The open $`3\times1\times L`$ slab has three cross-section faces at each of $`L+1`$ planes and ten longitudinal faces in each layer, including two shared by adjacent cubes. There are $`13L+3`$ plaquettes in total. Fix the longitudinal links and a bottom spanning tree to the positive sign. The three bottom face signs determine the three unfixed bottom links. In each layer the ten longitudinal face signs then determine the ten upper links, and the cube constraints give the required upper cross-section signs. This reduces the link sum to the allowed plaquette assignments, with constant gauge multiplicity.

Let $`s,t`$ be the triples of lower and upper signs, and set $`X_i=s_it_i`$. Summing the longitudinal weights subject to each cube's constraint gives, after dividing out the constant $`128`$,

```math
K(X)=1+b^4(X_1+X_2+X_3)+b^6(X_1X_2+X_2X_3)+b^8(X_1X_3+X_1X_2X_3).
```

To see the coefficients, expand the product of three parity projectors, one per cube. Choosing a subset of projectors leaves one factor $`X_i`$ for each chosen cube and one factor $`b`$ for each longitudinal face bordering exactly one chosen cube. Shared faces between two chosen cubes cancel. Single cubes have perimeter four, adjacent pairs have perimeter six, and the separated pair and full triple have perimeter eight.

## The reference path still works

As before, put $`H_t=\prod_{i=1}^3(1+bt_i)`$, $`A_{s,t}=H_tK(st)`$, $`0=(+,+,+)`$ and $`r=(1-b)/(1+b)`$ for $`0\le b<1`$. Here $`st`$ means entrywise sign multiplication. Let $`m(u)`$ count the minus signs in $`u`$. Each cube has a longitudinal face that belongs only to it. Holding $`s`$ fixed, flip one such face for each minus sign in $`u`$. This is a bijection between the allowed assignments for endpoints $`s,0`$ and $`s,u`$. Each flip changes the weight by a factor between $`r`$ and $`r^{-1}`$. Therefore

```math
\frac{H_u}{H_0}\frac{K(su)}{K(s0)}\le r^{m(u)}r^{-m(u)}=1.
```

The same argument applies when changing a lower endpoint with the upper endpoint fixed. Also $`K(uv)\le K(00)`$ because the coefficients of the displayed polynomial are nonnegative and its monomials are signs. Thus a path $`s\to u\to v\to t`$ is bounded by $`R_{s,t}=A_{s,0}A_{0,0}A_{0,t}`$, just as at width two. The reference path is one of the 64 summands, giving

```math
R_{s,t}\le (A^3)_{s,t}\le64R_{s,t}.
```

Conditioning on the remaining weight to the right gives every row the same probability distribution with mass at least $`1/64`$, by the argument in Cycle 30. The three-layer total-variation contraction is at most $`63/64`$. At separation $`d`$ the absolute change between two sign covariances is at most $`2(63/64)^{\lfloor d/3\rfloor}`$, uniform over lengths, couplings in the stated range, and nonnegative end weights with at least one positive entry at each end. The width-two comparison factor of $`16`$ fails here. At $`b=1/4`$ the all-negative to all-negative entry divided by its reference is about $`16.86692`$.

## Control and scope

With free ends, remove the cross-section weights while keeping the same local cube constraints and longitudinal weights. The normalized transition is $`K/8`$, and the conditional mean of any one sign is its current value times $`b^4`$. Its covariance at distance $`d`$ is $`b^{4d}`$. Under tuning $`b_L=1-1/(13L+3)`$ and $`d=\lfloor L/2\rfloor`$, the tuned covariance exceeds $`11/13`$ by Bernoulli's inequality. Subtracting the $`b=1/4`$ covariance leaves an error above $`4/5`$ for $`L\ge2`$. At length $`360`$ and separation $`180`$, the error is about $`0.857474`$ against the weighted bound $`0.777436`$.

The estimate uses a fixed transverse width, an open three-dimensional $`\mathbb{Z}_2`$ gauge slab, and local product weights including the cross-section weights. Its bound counts lattice layers and its constant depends on the number of cross-section states. Growing transverse width, four-dimensional non-Abelian fields and continuum physical-time decay remain separate problems. The analytic argument awaits independent review.

Run `python -B width_three_blocks.py` for 28,672 path checks and 448 block entries at seven rational couplings, plus direct longitudinal sign and gauge-fixed link sums. Add `--expect-width-two-factor` or `--expect-field-free-decay` to reproduce the respective failed comparisons.
