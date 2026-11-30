# Influence matrices for individual starting sections

We tested whether keeping each starting section separate could make a failed boundary comparison work in the smallest slab that failed with two-column groups. In this finite model, the comparison still failed for all 32 possible starting sections. This result concerns those particular block updates and leaves other estimates and the four-dimensional Yang–Mills problem open.

30 November 2026. **Exact finite-model computation.** [Common-matrix obstruction](../cycle-47.md) · [Reproduce the calculation](../computations/fixed_start_block_influence.py)

## What changes when the starting section is fixed

Keep strength $`b=1/2`$, four layers, a free end and the partition into consecutive groups of at most two columns. The common influence matrix has a contracting positive weight vector at widths one through four. The largest weighted rows with those vectors are about 0.450385, 0.586042, 0.894448 and 0.902227 respectively. Width five is the first failure in this family.

For each starting section $`s`$, let $`\mu_s`$ be the resulting law and let $`C_s`$ be the influence matrix for its actual conditional block laws. The entry for blocks $`i,j`$ takes the largest total variation distance when only block $`j`$ changes outside block $`i`$, with $`s`$ held fixed. The common matrix takes the entrywise maximum over $`s`$. It can combine entries whose maxima occur at different sections.

**Computation 1.** The parity calculation now adds the parity contributed by the fixed starting signs before enumerating the free signs. This gives 590 distinct pairs per section, compared with 662 in the common calculation. For example, the first-row, second-column entry is $`5763/23552`$ with all starting signs positive and $`8507/34528`$ with all starting signs negative. All 144 entries of the common matrix are recovered exactly by taking maxima over the 32 separate matrices.

For every section, the same positive vector
```math
v=(10,9,3,\ 15,17,8,\ 13,19,11,\ 6,11,8)
```
in layer order, with the left, middle and right block in each layer, satisfies
```math
C_s v\geq r v,\qquad r=\frac{24595916}{24542067}>1.
```
The matrix inequality is established by evaluating exact conditional probabilities for all 32 starting sections and checking 12 rational inequalities per section. The argument below proves what follows from that computation. The [hand certificate for the all-positive section](fixed-start-hand-certificate.md) gives a concrete pair of outside assignments for every nonzero entry used in its 12 row inequalities, including the two normalizing sums and the total-variation numerator. It therefore lets a reader check one complete section without running the program. No symmetry reducing the other 31 sections to this one is established here. Those 372 further row inequalities remain an exhaustive exact computation and would have to be listed with the same data for a complete software-free check of the all-section premise.

The minimum quotient equals $`r`$ at the ninth block for all 32 sections. Thus every positive weighting of each $`C_s`$ has a largest weighted row of at least about 1.002194. To see this, at a coordinate minimizing the ratio of any new weight to the corresponding entry of $`v`$, use the same nonnegative matrix comparison as in the [common-matrix calculation](../cycle-47.md#exact-bounds).

## The hypothesis that fails

Treat each disjoint block as one coordinate. Its space is finite with the discrete metric. The actual conditional resampling rules preserve their respective laws by conditioning and are quasilocal on this finite product. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117v1#page=8)

**Consequence of the computation.** When comparing $`\mu_s`$ with $`\mu_t`$, Corollary 2.6 requires $`(C_s^n e)_i`$ to tend to zero for every block $`i`$. Here $`e_j`$ is the probability that independent draws from the two laws disagree in block $`j`$. At $`b=1/2`$ both laws have full support, and each block has at least two states, so $`e`$ is strictly positive. There is therefore some $`\epsilon>0`$ with $`e\geq\epsilon v`$. Nonnegativity and the computed inequality give $`C_s^n e\geq\epsilon r^n v`$. This fails the vanishing-powers hypothesis before the theorem can use the discrepancy between the two sets of conditional laws. The same argument applies with $`s`$ and $`t`$ exchanged.

## Scope and replay

The obstruction concerns the actual block conditionals of this disjoint partition on the five-by-four slab. A different block cover, a different choice of update rules or a different comparison theorem could behave differently. The second command requires the separate starting sections to restore strict contraction and exits with status 1 when it finds the expansion certificate.

~~~sh
python -B computations/fixed_start_block_influence.py
python -B computations/fixed_start_block_influence.py --require-fixed-start-contraction
~~~
