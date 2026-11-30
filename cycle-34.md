# Cycle 34. Compare a single plaquette with the whole cross section

We tested whether widening the model slab makes a single square face keep more memory of its starting conditions. It did in the coupled examples we checked, while independent strips kept exactly the same local response as the whole cross section became easier to distinguish. The calculation concerns finite lattice slabs with free ends, and width-independent decay and the Yang–Mills mass gap remain open.

30 November 2026. **Classification: exact model computation and analytic control.** [The width-three slab model](cycle-32.md) · [Exact width comparison](plaquette_width.py)

## How much of the starting state is visible

Use a width-$`w`$ open slab made of one row of cubes per layer. Each cross section has $`w`$ plaquette signs. With the same weight $`1+bf`$ for every face sign $`f`$, the longitudinal kernel is a sum over subsets of the cubes in a layer. A subset $`S`$ contributes $`b^{4|S|-2a(S)}\prod_{i\in S}s_it_i`$, where $`a(S)`$ counts adjacent pairs in $`S`$. The exponent counts the boundary edges of the subset because each shared edge between two chosen cubes is counted twice in the single-square perimeters. The transfer entry $`A_{s,t}`$ multiplies this kernel by the cross-section face weight at $`t`$. The calculation agrees entry by entry with the earlier transfer matrices at widths two and three.

After $`d`$ layers with a free terminal boundary, normalize row $`s`$ of $`A^d`$ to a probability distribution $`P_s(t)`$. Use the middle plaquette, choosing the left of the two middle ones at even widths. The local influence is the largest change in its probability of a positive sign when the entire starting section changes. The whole-section influence is the largest total-variation distance between any two rows. In formulas,

```math
D_{\mathrm{loc}}=\max_{s,s'}|P_s(t_c=+)-P_{s'}(t_c=+)|,\qquad
D_{\mathrm{whole}}=\max_{s,s'}\frac12\sum_t|P_s(t)-P_{s'}(t)|.
```

The local quantity is at most the whole-section quantity because it uses one event. It also bounds the magnitude of the free-end covariance of the two central plaquette signs. Conditioning on the first sign averages rows separately on its two values, so the difference of their positive probabilities is at most $`D_{\mathrm{loc}}`$. The covariance is this difference times $`4p(1-p)`$, where $`p`$ is the probability of a positive first sign.

## Coupled slabs have a small local change

At $`b=1/2`$ and one layer, the exact local values at widths one, three and five were $`16/341`$, $`3267/58483`$ and $`5175625/91303073`$. The corresponding rounded influences were

| Width | Single plaquette | Whole section |
| ---: | ---: | ---: |
| 1 | 0.046921 | 0.046921 |
| 3 | 0.055862 | 0.079908 |
| 5 | 0.056686 | 0.098994 |

At width five the free-end covariance was about $`0.037338`$. The ratio of the local influence after two layers to that after one was about $`0.045448`$ at width one and $`0.051758`$ at width three. Thus the coupled example changes the local influence itself and retains a larger fraction over this measured step. The calculation covers widths one through five, five rational values of $`b`$ from $`1/4`$ to $`127/128`$, and separations $`1,2,3,6`$.

## Independent strips give a known answer

For the control, separate the strips and keep the same one-strip face weights. The transfer matrix is a tensor product of the one-strip matrices. Matrix powers, free-end row normalization and projection onto one coordinate then give exactly the one-strip probability at every width and separation. The same factorization makes the free-end one-strip covariance independent of width.

At $`b=1/2`$ and one layer the one-strip positive probabilities are $`17/22`$ and $`45/62`$ for the two starting signs. The local difference is $`16/341`$ at every width. At width three the all-positive destination event alone gives a whole-section difference of $`3134476/39651821`$, about $`0.079050`$. At width five the exact whole-section comparison gives about $`0.098780`$. More generally, for any fixed separation at which the two one-strip probabilities differ, the whole-section distance tends to one. Starting every strip with the same sign gives a product distribution. The fraction of positive signs concentrates around its own mean as the width grows, so the event that this fraction exceeds the midpoint of the two means distinguishes the two starting states.

This control shows that a growing whole-section distance can come from combining many local observations whose behavior stays the same. The coupled sweep also rules out literal width invariance of the local influence. It gives no bound uniform over growing widths and unbounded separations, arbitrary end weights or continuum physical distances. Iterating a local projection would require additional control of how the other plaquettes affect the next step.

Run `python -B plaquette_width.py` for 100 exact cases in each model. Add `--expect-unchanged-local` to reproduce the failed claim that the coupled width-three local influence is at most its width-one value.
