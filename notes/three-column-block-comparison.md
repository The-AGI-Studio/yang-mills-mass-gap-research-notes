# Three-column block influence in finite gauge slabs

We tested whether grouping three columns of squares at a time can make boundary changes shrink in the same two slab models where groups of two columns failed. At both tested widths, the chosen weights make the three-column influence matrix contract, while equal weights fail this matrix test. This is a result about two finite gauge slabs, with the Yang–Mills existence and mass-gap problem still open.

30 November 2026. **Exact finite-model computation.** [Two-column comparison](../cycle-47.md) · [Reproduce the computation](../computations/three_column_block_comparison.py)

## Matched comparison

Use four layers, width five or six, interaction strength $`b=1/2`$, a fixed starting section and a free terminal section. The [joint law](../cycle-40.md) keeps every layer's weight. The three-column partition assigns each layer's first three columns to its left block and the remaining columns to its right block. Each column contributes its section sign and the side sign to its left. The right block also takes the outer right side sign. There are eight blocks, ordered left then right within each layer. The blocks contain six and five signs at width five, and six and seven signs at width six.

**Definition 1.** The entry $`C_{ij}`$ is the largest total variation distance between two conditional laws of block $`i`$, when only block $`j`$ changes outside it. The maximum also ranges over fixed starting sections, so this matrix bounds the influence for every such section. For positive weights $`v_i`$, set
```math
q(v)=\max_i \frac{(Cv)_i}{v_i}.
```
When $`q(v)<1`$, nonnegativity gives $`C^nv\leq q(v)^nv`$ for each positive integer $`n`$. The conditionals of the blocks are local update rules on finite product spaces with the discrete metric. Thus this inequality suffices for the matrix-power condition in the finite version of the comparison theorem. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117v1#page=8)

## The exact comparison

**Computation 2.** The single choice $`v=(12,8,20,16,19,19,11,14)`$ gives the following bounds. The two-column lower bounds hold for every positive weighting of the respective two-column matrices.

| Width | Two columns, lower bound for every weighting | Three columns, equal weights | Three columns, weights $`v`$ | Distinct three-column parity pairs |
| --- | ---: | ---: | ---: | ---: |
| 5 | $`53632045/53546328`$ ≈ 1.001601 | 1.158530 | 0.993317 | 1,684 |
| 6 | $`45498725075/44835574784`$ ≈ 1.014791 | 1.158530 | 0.993317 | 3,976 |

Both three-column matrices have their largest weighted quotient in the first row. Its three nonzero entries, in columns two, three and four, are $`329039/1334761`$, $`597397/1835178`$ and $`128821/599659`$. The quotient is
```math
\frac{8(329039/1334761)+20(597397/1835178)+16(128821/599659)}{12}
=\frac{4377189989408115143}{4406637377349425466}<\frac{199}{200}.
```
The other seven weighted rows are checked by exact enumeration. The largest equal-weight row is the third row. Its four nonzero entries are $`2265403/6095272`$, $`329039/1334761`$, $`597397/1835178`$ and $`128821/599659`$. Their sum is $`5186285872192043263316897/4476608903385231209832792>1`$. The matched two-column computation checks 662 and 956 parity pairs respectively. Its lower bounds come from positive vectors with $`C v\geq r v`$ for $`r>1`$, as detailed in the [two-column note](../cycle-47.md#exact-bounds).

**Question 3 (open).** Does a partition with three-column maximum size admit a bound away from one for arbitrary widths and lengths at this strength? This calculation covers two widths at length four and the common bound of about 0.993317 is still above the earlier target of 0.91. At width seven a third block would enter each layer and the displayed vector would no longer have the right length.

## Appendix. Reproducing the computation

The calculation uses [parity enumeration](../slab_width_blocks.py) to find each maximum. For the factors meeting a target block, an outside configuration matters only through the product of its signs in each factor. The script generates all attainable vectors of these products by flipping the outside signs. It compares every distinct pair with common signs outside the varying block, using exact rational total variation distances. The false variant requires all the three-column equal-weight rows to contract and exits with status 1.

~~~sh
python -B computations/three_column_block_comparison.py
python -B computations/three_column_block_comparison.py --require-equal-weight-contraction
~~~
