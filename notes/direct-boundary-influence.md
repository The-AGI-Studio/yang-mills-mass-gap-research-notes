# Direct boundary influence across four slab layers

We tested how much flipping a starting square changes the chance that a later square has a positive sign. In the widest finite slab we tested, the largest summed influence fell from about 0.06755 at the first layer to 0.00001273 at the fourth, even though the earlier comparison test failed. This shows decay across the four measured layers of that model and leaves the continuum Yang–Mills problem open.

30 November 2026. **Exact finite-model computation.** [The failed comparison](fixed-start-block-influence.md) · [Reproduce the calculation](../computations/direct_boundary_influence.py)

## What is measured

Use the [finite gauge slab law](../boundary-influence-z2-slabs.md) at weight parameter $`b=1/2`$, with four layers, widths one through five, fixed starting signs and a free end. For target column $`i`$ at depth $`d`$, let $`m_{d,i}(s)`$ be the probability of a positive sign for the starting section $`s`$. Reverse the starting sign in column $`j`$ to get $`s^{(j)}`$. The reported maximum at each depth is
```math
\max_i \alpha_i(d),\qquad \alpha_i(d)=\sum_{j=1}^w
\max_s |m_{d,i}(s)-m_{d,i}(s^{(j)})|.
```
Each maximum over starting sections is taken before summing, so the worst starting section may differ between summands.

Let $`T(s,t)`$ be the one-layer weight from section $`s`$ to section $`t`$, including the weight on $`t`$ and summing the side signs. Write $`P_i`$ for multiplication by the indicator that the $`i`$th sign of a section is positive. The numerator of the desired probability sums the first $`d`$ layers, with that indicator, and the rest of the slab. The denominator sums the same configurations without the indicator:
```math
m_{d,i}(s)=\frac{(T^d P_i T^{4-d}\mathbf{1})(s)}{(T^4\mathbf{1})(s)}.
```
This retains every later-layer weight. The computation applies the [integer transfer matrix](../plaquette_width.py) to vectors and takes the indicated maxima with rational arithmetic.

## Calculated values

**Computation 1.** The table gives the maximum target influence at each layer, rounded after computing the exact fractions. The largest influence occurs at the central column for odd widths and at either central column for even widths.

| Width | Layer 1 | Layer 2 | Layer 3 | Layer 4 |
| --- | ---: | ---: | ---: | ---: |
| 1 | 0.045376404660 | 0.002059159229 | 0.000093584633 | 0.000004391068 |
| 2 | 0.054255465831 | 0.002745405831 | 0.000138974852 | 0.000007222418 |
| 3 | 0.064466786433 | 0.003574180644 | 0.000197092263 | 0.000011066623 |
| 4 | 0.065995467066 | 0.003712747853 | 0.000208236134 | 0.000011889888 |
| 5 | 0.067546292015 | 0.003853571349 | 0.000219589359 | 0.000012730626 |

In these cases widening increases the influence at a fixed depth. For each tested width, the maximum at the next layer is strictly below $`3/50`$ times the preceding maximum. At width five the last three ratios are about 0.057051, 0.056983 and 0.057975.

**Control 2.** At $`b=0`$ the transfer rows are identical, so the starting section cancels from the probability. All 60 target influences in the same dimensions are zero. A second control deliberately requires a width-five terminal influence of at least $`1/1000`$. The exact terminal value is smaller, and that command exits with status 1.

The earlier two-column block test used a sufficient condition for a comparison theorem. That condition failed on the slab whose single-square probabilities are measured here. The four-layer calculation leaves decay at arbitrary width or length open.

~~~sh
python -B computations/direct_boundary_influence.py
python -B computations/direct_boundary_influence.py --require-terminal-floor
~~~
