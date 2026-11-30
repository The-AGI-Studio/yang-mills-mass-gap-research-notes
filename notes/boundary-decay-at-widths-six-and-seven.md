# Boundary decay at widths six and seven

We tested whether the width-five decay rate survives when two wider slabs have more signs in each layer. In this finite gauge model the old 18-layer test fails at both wider widths, but longer groups of layers recover the same rate and the measured effect on a single square stays small. The calculation covers these two additional widths at any length and leaves decay with one bound for all widths, and the continuum Yang–Mills problem, open.

30 November 2026. **Exact finite certificates with a written deduction.** [Width-five estimate](width-five-transfer-decay-at-every-length.md) · [Reproduce the comparisons](../computations/wider_slab_transfer_decay.py)

## The common benchmark

Use the same gauge slab at weight parameter $`b=1/2`$, with free sides, a fixed starting section and a free end. Set $`q=3/50`$. For width $`w`$, let $`T_w`$ be its transfer on the $`2^w`$ sign sections, and let $`R_m`$ be the largest cross-ratio of any two rows of $`T_w^m`$. The [row comparison](width-five-transfer-decay-at-every-length.md#a-bound-that-keeps-the-later-layers) bounds their normalized total variation distance, under any common positive final weight, by

```math
\eta_m=\frac{\sqrt{R_m}-1}{\sqrt{R_m}+1}.
```

This is a bound for comparing entire sections. The direct observable is the chance of a positive sign in one target column. As before, sum the largest change from each possible starting-sign flip and then take the maximum over target columns. Denote this quantity at depth $`d`$ and slab length $`L`$ by $`A_w(d,L)`$. Its normalization includes the weight of the remaining $`L-d`$ layers.

## Compare them at the same depth

**Computation 1.** Each entry is divided by $`q^{18}`$, so one marks the same benchmark in all columns. The whole-section calculation permits every positive final weight. The two direct calculations use the actual free-end slab, first ending at depth 18 and then with six layers still to come.

| Width | Whole-section bound, depth 18 | Direct influence, length 18 | Direct influence, length 24 |
| --- | ---: | ---: | ---: |
| 5 | 0.999104 | 0.385993 | 0.376268 |
| 6 | 1.354050 | 0.425711 | 0.415336 |
| 7 | 1.710507 | 0.465640 | 0.454614 |

The old whole-section test misses at widths six and seven. The direct effect remains below half the benchmark in both wider slabs at the two tested lengths. The two columns represent different quantities: the whole-section bound controls arbitrary observables for a pair of starting sections, while the direct calculation uses a specified local observable and sums its single-flip effects.

The four-layer runs give a check nearer the start. At width six the maximum influence goes from about 0.06775467 to 0.00001286261, and at width seven from 0.06796335 to 0.00001299476. Their largest adjacent ratios are about 0.058138 and 0.058298, respectively. Those ratios describe the four-layer runs.

## Longer groups recover the rate at both widths

**Computation 2.** The checker locates the maximum odds ratio by scanning all columns for each unordered row pair and comparing integer products. At each displayed power the all-positive and all-negative rows, with those same two columns, give a maximum. For a target $`a=q^m`$, the pass/fail comparison uses the exact inequality $`R_m<((1+a)/(1-a))^2`$.

| Width | Checked power just below the passing one | Ratio to target | Passing power $`B`$ | Ratio to target |
| --- | ---: | ---: | ---: | ---: |
| 5 | 17 | 1.081335 | 18 | 0.999104 |
| 6 | 22 | 1.019194 | 23 | 0.949959 |
| 7 | 26 | 1.007641 | 27 | 0.944016 |

For each residual power $`1\leq r<B`$, the calculation also checks every row pair differing by one sign, with threshold $`(8/5)q^r`$. All 4,224 residual checks at width six and all 11,648 at width seven pass.

**Deduction 3.** Split $`d`$ into a residual of length $`r`$ followed by complete groups of length $`B`$. The [normalization identity](width-five-transfer-decay-at-every-length.md#a-bound-that-keeps-the-later-layers) passes each later weight into the preceding group. Each complete group contracts the oscillation by $`q^B`$ or less. For a nonzero residual, one starting flip contributes at most $`(8/5)q^d`$ after the groups. With zero residual, a pair of starts contributes at most $`q^d`$. Summing over the $`w`$ possible starting flips gives

```math
A_w(d,L)\leq \frac{8w}{5}q^d,\qquad L\geq d\geq1,\qquad w=6,7.
```

The same estimate allows any positive weight at the measured section. Its prefactors are $`48/5`$ and $`56/5`$ at the two widths. The increasing group lengths and the factor $`w`$ leave an estimate uniform in width open.

**Control 4.** The second command deliberately keeps 18 layers at every width. It exits with status 1 because the whole-section test misses at both new widths. The script decides using exact integers and fractions. The decimal ratios are for reading the tables.

~~~sh
python -B computations/wider_slab_transfer_decay.py
python -B computations/wider_slab_transfer_decay.py --require-eighteen-at-every-width
~~~
