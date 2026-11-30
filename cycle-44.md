# Cycle 44. Compare two block sizes as the slab widens

We tested two ways of updating groups of squares in wider versions of the same four-layer slab model. Whole-layer updates passed the decay comparison at widths three and four, while smaller blocks passed only after giving different blocks different weights. These finite results leave open whether one decay bound works at every width and whether such a bound transfers to four-dimensional Yang–Mills.

30 November 2026. **Exact model computation.** [Previous block comparison](cycle-42.md) · [Reproduce the width test](slab_width_blocks.py)

## Keep the law and vary the update partition

Keep four layers, strength $`b=1/2`$, a fixed starting section and a free end. Within each layer the signs are the $`w`$ section signs and the $`w+1`$ side signs from Cycle 40. First update all $`2w+1`$ signs of a layer at once. Then split each layer from the left into groups of two columns, with a final one-column group if needed. Each group takes the section sign and the left side sign of each of its columns. The last group also takes the outer right side sign. The groups partition the same joint variables into blocks of at most five signs.

To compute each block conditional, keep every cube factor meeting the block, including those from the following layer. Exterior-only factors cancel in the normalization. For each remaining factor, the exterior signs enter only through their parity. A flip of an exterior sign toggles a specified set of these parities. Taking all sums modulo two of the toggles enumerates all possible exterior parity patterns. For an entry of the comparison matrix, vary the signs from one other block and keep the rest fixed. The script removes duplicate pairs of parity patterns and computes the greatest total variation using the integer-weight formula from Cycle 42.

## Compare the row bounds

For each partition let $`C`$ be the matrix of maximal changes in block conditionals, using the discrete metric on each block. Each entry is a maximum over all outside signs and all fixed starting sections. This gives a common entrywise bound for the four-layer slab at each width.

| Slab width | Whole-layer row bound | Two-column row bound with equal weights | Two-column row bound with the same positive weights |
| --- | --- | --- | --- |
| 2 | $`18527027/31613834`$, about 0.586042 | Same partition | — |
| 3 | $`3718507250939/5390144878968`$, about 0.689871 | $`44741062841/41778603776`$, about 1.070909 | $`3437929916611/3843631547392`$, about 0.894448 |
| 4 | $`1782467096288007929/2240346764851211648`$, about 0.795621 | $`44741062841/41778603776`$, about 1.070909 | $`1696099365632545/1879902252186616`$, about 0.902227 |

At both wider widths the same four influences into the left block of layer two give the largest equal-weight row. They are $`13361/41984`$ from the prior layer's left block, $`8507/34528`$ from the other block in the same layer, and $`9261/31744`$ and $`817/3808`$ from the two blocks in the following layer.

For the weighted check use the vector $`v=(32,21,50,41,46,47,24,31)`$, in layer order and left block before right. The reported weighted row bound is the largest $`(Cv)_i/v_i`$. It is below $`91/100`$ at both wider widths. This is a certificate in the norm with weights $`v`$, and its value can depend on that choice. The file exhausts 126, 1148 and 9720 distinct parity pairs for whole layers at widths two, three and four. It checks another 222 and 516 pairs for the two-column partitions.

The finite block spaces with discrete metrics, invariant conditional updates and positive weights satisfy the local and regularity hypotheses of the comparison theorem. The row bound below one, with equal or positive weights as specified, makes the required matrix powers decay. The equal-weight failure for the smaller blocks shows why that test alone would miss a valid weighted certificate. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8)

## What could be uniform in width

The whole-layer upper bounds increase at each tested width. An upper bound below one at every tested width gives no common margin for arbitrarily wide slabs. Even an equal-weight row above one would leave weighted comparisons open. For the smaller blocks, a width-uniform comparison would need a common strict bound below one and positive weights whose upper-to-lower ratio stays bounded as more blocks are added. The same vector works at these two widths. Wider slabs introduce interior groups with new combinations of neighbors, so this remains a finite test.

~~~sh
python -B slab_width_blocks.py
python -B slab_width_blocks.py --require-equal-weight-contraction
~~~

The second command exits with status 1 on the two-column equal-weight comparison.
