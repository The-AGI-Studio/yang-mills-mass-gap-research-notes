# Three-column block influence at widths seven and eight

We tested what happens when a slab is wide enough for a three-column group to have neighbors on both sides. In these two finite models, the comparison failed at both widths for every way of weighting the groups. This identifies a limit of one comparison method and leaves decay in the wider models and the four-dimensional Yang–Mills problem open.

30 November 2026. **Exact finite-model computation.** [Widths five and six](three-column-block-comparison.md) · [Reproduce the calculation](../computations/wider_three_column_blocks.py)

## Model and calculation

Keep the same four-layer law at $`b=1/2`$, with fixed starting signs and a free end. Divide each layer into consecutive groups of at most three columns as in the earlier calculation. At widths seven and eight there are three blocks per layer. They contain respectively $`6,6,3`$ and $`6,6,5`$ active signs.

For the common matrix $`C`$, each entry is the largest change in the conditional distribution of one block when only a second block changes, maximized over all starting sections. The calculation compares conditional laws in total variation using the exact parity enumeration in the [matrix calculation](../slab_width_blocks.py).

**Computation 1.** The same positive vector works at both widths as an expansion witness. Its entries are in layer order, with the left, middle and right block in each layer:
```math
v=(11,11,4,\ 16,19,9,\ 15,20,11,\ 7,13,8).
```

| Width | Minimum of $`(Cv)_i/v_i`$ | Maximum of $`(Cv)_i/v_i`$ | Distinct parity pairs |
| --- | ---: | ---: | ---: |
| 7 | $`715/697`$ ≈ 1.025825 | $`25970393293/21128916998`$ ≈ 1.229140 | 4,414 |
| 8 | $`11400216095161815097289/10977511654642936496940`$ ≈ 1.038506 | $`86017613/69626704`$ ≈ 1.235411 | 4,708 |

At both widths the largest equal-weight row is $`67592996546350395335877061/42851714699503670155486830`$, about 1.577370. The exact quotients for $`v`$ give more information. Let $`r`$ be the minimum in the table and let $`w`$ be any positive vector. Choose an index $`i`$ at which $`w_i/v_i`$ is smallest. Then $`w\geq (w_i/v_i)v`$ coordinatewise, so nonnegativity gives $`(Cw)_i\geq r w_i`$. Thus every weighted maximum is at least $`r>1`$.

**Control 2.** The same three-column construction and strength at width six admit a positive vector with largest weighted row $`4377189989408115143/4406637377349425466`$, about 0.993317. That slab has only two blocks per layer.

## Scope and replay

The width-seven and width-eight computations rule out positive reweighting of these two common matrices. The test leaves different partitions, comparisons tied to individual starting sections and any estimate uniform in width open. The second command deliberately requires strict contraction on both larger matrices and exits with status 1 after the exact lower bounds are checked.

~~~sh
python -B computations/wider_three_column_blocks.py
python -B computations/wider_three_column_blocks.py --require-contraction
~~~
