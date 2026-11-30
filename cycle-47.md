# Two-column block comparisons at widths five and six

We tested whether the weights that helped smaller groups of squares in narrower slabs could still give a decay comparison when a group has neighbors on both sides. In the four-layer slab model, no choice of positive weights makes this comparison matrix contract at either of the two wider widths. This rules out one comparison for these finite models and leaves other ways to group the squares, as well as the four-dimensional Yang–Mills problem, open.

30 November 2026. **Exact finite-model computation.** [Earlier width comparison](cycle-44.md) · [Reproduce the matrix tests](slab_width_obstruction.py)

## The comparison matrix

Use the same four-layer joint face law at strength $`b=1/2`$, with the starting section fixed and the end free. Divide every layer into consecutive groups of two columns, allowing a final one-column group at width five. Each group takes its section signs and their left side signs. The last group also takes the outer right side sign. There are three blocks per layer, and the largest block contains at most five signs.

**Definition 1 (common influence matrix).** For each ordered pair of blocks, take the largest total variation change in the conditional law of the first block when only the second block changes. Take each maximum over all fixed starting sections as well. The resulting matrix $`C`$ is an entrywise upper bound, common to all those starting sections. A positive vector $`w`$ gives a weighted row bound $`\max_i (Cw)_i/w_i`$. A bound strictly below one implies that the powers of this comparison matrix vanish. This is the comparison condition used here. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117v1#page=8)

## Exact bounds

**Computation 2 (equal weights and insertion of middle weights).** The largest equal-weight row is $`3287268168815/2190254368148`$, about 1.500861, at both widths. It occurs at the middle blocks in layers two and three. Keeping the width-four edge weights and inserting the four middle weights $`34,59,61,37`$ gives a largest row of $`72700144291043/64612503860366`$, about 1.125171, at both widths.

**Computation 3 (all positive weights).** The following positive vectors give lower bounds for the largest row under *every* positive weighting. The entries of each vector are ordered by layer, with the left, middle and right blocks in that order.

| Width | Vector $`v`$ | Minimum of $`(Cv)_i/v_i`$ |
| --- | --- | --- |
| 5 | $`(27,27,10,39,48,24,35,50,30,16,30,23)`$ | $`53632045/53546328`$, about 1.001601 |
| 6 | $`(11,11,5,15,19,11,13,20,14,6,12,10)`$ | $`45498725075/44835574784`$, about 1.014791 |

To see why these numbers apply to every weighting, let $`r`$ be the minimum in a row of the table. The calculation gives $`Cv\geq rv`$ coordinatewise. For arbitrary positive weights $`w`$, let $`t=\min_i w_i/v_i`$ and choose a coordinate $`i`$ where this minimum is attained. Then $`w\geq tv`$, so nonnegativity gives $`(Cw)_i\geq t(Cv)_i\geq r w_i`$. The largest weighted row is therefore at least $`r>1`$. In particular it cannot be as small as $`91/100`$, even with all the old edge weights free to change.

**Question 4 (open).** Can a different partition or a comparison that keeps track of the actual fixed starting section recover a bound uniform in width? The calculation rules out reweighting this common matrix for this partition. It gives no obstruction to decay of correlations by another estimate.

## Appendix. How the computations were checked

The computation retains the future factors and uses the same parity enumeration as the earlier width test. It makes 662 distinct parity-pair comparisons at width five and 956 at width six. Every comparison and vector inequality uses rational arithmetic with no rounding. The false variant asks for a bound of at most $`91/100`$ despite the exact lower bounds and exits with status 1.

~~~sh
python -B slab_width_obstruction.py
python -B slab_width_obstruction.py --require-091
~~~
