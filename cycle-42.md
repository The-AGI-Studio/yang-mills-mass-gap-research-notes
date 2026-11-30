# Cycle 42. Update a whole slab layer at once

We tested whether changing five squares together restores the comparison test in the two-by-four slab model. It did, with a largest influence sum of about 0.586, while updates of one square at a time still failed in the same model. This result concerns the stated finite slab, and wider slabs and four-dimensional Yang–Mills remain outside the calculation.

30 November 2026. **Exact model computation.** [The joint slab law](cycle-40.md) · [Reproduce the block comparison](slab_layer_blocks.py)

## Keep the later layers in the law

Keep width two, four layers, a fixed starting section and a free end as in Cycle 40. A block is one layer with its two section plaquettes and three side plaquettes. Write the varying signs as $`x_1,x_2,y_0,y_1,y_2`$, the previous section signs as $`s_1,s_2`$, and the two sign products in the following layer as $`t_i=x'_i y'_{i-1}y'_i`$ for columns $`i=1,2`$.

The conditional weight is the product of the five face weights, the two factors $`1+b^2s_i x_i y_{i-1}y_i`$ from this layer, and the two factors $`1+b^2t_i x_i`$ from the following layer. The final layer omits these last two factors. All other factors are constant under the update and cancel on normalization. Thus changing the update keeps the same joint law, including the later-layer weights. The script checked all 32 local states for 52 representative boundary conditions against the full joint weight of Cycle 40.

## Compare the full block laws

At $`b=1/2`$, scale the face weights to 3 or 1 and the cube factors to 5 or 3. For two lists of integer weights $`w_a,u_a`$ on the 32 states, with totals $`W,U`$, the total variation distance of the normalized laws is

```math
\frac{\sum_a |w_a U-u_a W|}{2WU}.
```

Changing the left block can realize all four previous section patterns. Changing the right block can realize all four pairs of products $`t_i`$, for example with both of its section signs chosen freely and all its side signs positive. Only these patterns matter. The exact comparison covers 24 pairs with the right pattern held fixed, 24 with the left pattern held fixed and six at the free end. The fixed starting section in the first row ranges over all four choices for that row's uniform upper bound.

| Entry | Largest total variation |
| --- | --- |
| Influence from the left on a block with a right neighbor | $`6214/20881`$ |
| Influence from the right | $`3057/10598`$ |
| Influence from the left on the last block | $`892/3133`$ |
| Largest row sum, attained at an interior block | $`18527027/31613834`$ |

Apply the single-site comparison theorem with the blocks as coordinates. The coordinate spaces are finite with the discrete metric, so the distance between update distributions is total variation. The positive block conditional update preserves the joint law, the kernels are quasilocal, and bounded local observables have finite coordinate oscillations. Nonadjacent blocks do not appear in the conditional and contribute zero. The maximum row sum is below one, so the matrix powers decay and their weighted row sums vanish. This is a certificate for this partition of the stated rectangle. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8)

## Controls and limits

At zero strength, every one of the 20 boundary-indexed block weight lists is the same 32-entry constant list, so every normalized block law is uniform and every influence entry is zero. At strength one half, switching back to single-plaquette updates on the same joint law gives the positive vector from Cycle 40 with minimum scaled excess 13. Requiring a contraction certificate for that single-site comparison fails.

~~~sh
python -B slab_layer_blocks.py
python -B slab_layer_blocks.py --require-singleton-contraction
python -B slab_layer_blocks.py --bias-zero-strength
~~~

The second and third commands exit with status 1. The biased example gives the same nonuniform law in every context. It therefore has zero influence across contexts, while the direct check of the weights rejects it. The comparison uses layers of five signs. It gives no control independent of block width or local coupling and no estimate for the continuum theory.
