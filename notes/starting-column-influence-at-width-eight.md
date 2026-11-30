# Starting-column influence at width eight

We measured how much changing each of the eight starting squares affects a square in the middle of the slab. For this finite gauge model, nearby squares contribute most, while the share coming from more distant columns grows as the measured square moves deeper into the slab. The exact calculations support testing a bound that falls with both depth and sideways distance, and leave a bound for every width and the continuum Yang–Mills problem open.

30 November 2026. **Exact finite computation.** [The conjecture being tested](conjecture-for-width-uniform-boundary-decay.md) · [Recompute all profiles](../computations/spatial_boundary_profile.py)

## What is measured

At strength $`b=1/2`$, take the width-eight slab with fixed starting signs, free sides and a free end. Index columns from 1 to 8. For each of the two central targets $`i=4,5`$, depth $`d`$ and number $`h`$ of later layers, compute the finite probability of a positive target sign in the slab of length $`d+h`$. The contribution $`c_{ij}(d,h)`$ is the maximum absolute change in that probability when starting sign $`j`$ is flipped. The maximum over starting sections is taken separately for each $`j`$.

Use the [normalized transfer](width-five-transfer-decay-at-every-length.md#1-statement-and-normalization) with final vector $`T^h\mathbf 1`$. In vector notation the probability is

```math
m_{d,h,i}(s)=\frac{(T^d P_i T^h\mathbf 1)(s)}{(T^{d+h}\mathbf 1)(s)},
```

where $`P_i`$ keeps only sections with a positive sign in column $`i`$. The exact calculation varies $`h`$ over $`0,1,2,4,8`$ and $`d`$ over $`1,2,3,4,8,12,18`$. The two targets give 70 profiles of eight contributions each. The target-five profile is the exact reversal of the target-four profile.

## How the contributions spread

**Computation 1.** Put $`q=3/50`$. The table gives each contribution divided by $`q^d`$, for target column 4 with eight later layers retained. “Far share” is the fraction of the unscaled sum that comes from columns at sideways distance at least two.

| Depth | Start 1 | Start 2 | Start 3 | Start 4 | Start 5 | Start 6 | Start 7 | Start 8 | Far share |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0.000966 | 0.010053 | 0.095259 | 0.920245 | 0.095327 | 0.010140 | 0.001062 | 0.000103 | 1.97% |
| 2 | 0.001367 | 0.014410 | 0.124632 | 0.800232 | 0.124745 | 0.014551 | 0.001511 | 0.000148 | 2.96% |
| 3 | 0.002158 | 0.020399 | 0.146386 | 0.693013 | 0.146543 | 0.020625 | 0.002416 | 0.000234 | 4.44% |
| 4 | 0.003087 | 0.026135 | 0.159240 | 0.602832 | 0.159438 | 0.026464 | 0.003498 | 0.000368 | 6.07% |
| 8 | 0.007258 | 0.043182 | 0.164366 | 0.364811 | 0.164718 | 0.044049 | 0.008692 | 0.001238 | 13.08% |
| 12 | 0.010468 | 0.049427 | 0.140656 | 0.238113 | 0.141161 | 0.050920 | 0.013306 | 0.002365 | 19.57% |
| 18 | 0.012048 | 0.045925 | 0.100273 | 0.138479 | 0.101016 | 0.048263 | 0.016754 | 0.003727 | 27.16% |

Across the grid each contribution is strictly positive and below $`q^d(1/2)^{|i-j|}`$. Each summed influence is below $`(6/5)q^d`$. The largest sum divided by $`q^d`$ is about 1.156753 at depth one with no later layers. At depth 18 the profile with no later layers differs from the one with eight later layers. The program prints every horizon and depth. The listed absolute bounds use exact comparisons and the decimals are rounded displays.

**Control 2.** Replacing the absolute bound by $`c_{ij}(d,h)\leq c_{ii}(d,h)(1/2)^{|i-j|}`$ fails. At depth 12 with eight later layers the contribution from column 5 is about 0.592834 times the contribution from column 4, above the proposed half. This compares two exact entries of the same profile. The total can keep shrinking even as influence spreads across a larger share of the starting section.

~~~sh
python -B computations/spatial_boundary_profile.py
python -B computations/spatial_boundary_profile.py --require-relative-half-profile
~~~

The finite grid leaves deeper slabs, larger remaining horizons and wider slabs open. A width-uniform estimate needs an absolute sideways bound that can be summed before taking the width arbitrarily large.
