# Cycle 38. Follow the weights from later slab layers

We tested how the later layers of the slab model change the influence of one starting square on a square in the next layer. The low-strength examples stayed below the earlier bound, but removing the future weights gave the wrong two-layer probability and hiding those later layers created new dependencies between distant squares. These finite model checks leave open a uniform bound over widths and lengths, as well as the continuum limit and the four-dimensional Yang–Mills mass gap.

30 November 2026. **Exact model computation.** [One-layer bound](cycle-36.md) · [Reproduce the computation](slab_future_weights.py)

## The actual one-layer step within a longer slab

Let $`A(s,t)`$ be the unnormalized one-layer transfer weight. With a free end, the weight remaining after the first section $`t`$ when there are $`h`$ more layers is $`F_h(t)=(A^h\mathbf{1})(t)`$. The first-step conditional probability within the longer slab is

```math
Q_h(s,t)=\frac{A(s,t)F_h(t)}{F_{h+1}(s)}.
```

At $`h=0`$ the weights are all one. The control removes the future weights by replacing $`F_h`$ with $`\mathbf{1}`$ and using $`Q_0`$ at each step. Under the actual weights, the denominators cancel in the product of the conditional steps and give the row-normalized transfer power. For each target column, we sum the maximal changes in its positive-sign probability over single starting flips, as in Cycle 36.

## Results with and without future weights

The exact sweep uses strengths $`1/4`$, $`1/2`$, $`3/4`$, $`31/32`$, widths one, three, five, seven, and remaining horizons zero, one, two, four, eight. This gives 80 settings and 320 target rows. The largest of the 128 rows with positive horizon at strength at most $`1/2`$ was about $`0.068068`$, below $`20/63`$. It occurs at strength $`1/2`$, width seven, central column and horizon one.

| Central output row | No future layers or weights | One future layer weighted |
| --- | ---: | ---: |
| Strength $`1/2`$, width three | $`2557071/38657263\approx 0.066147`$ | $`4796462096393/74268180949893\approx 0.064583`$ |
| Strength $`31/32`$, width five | $`1.108057`$ | $`0.082916`$ |

At width three and strength $`1/2`$, with all starting signs positive, the probability that the central sign is positive two layers later is $`3835/5019`$, about $`0.764096`$. Composing two copies of $`Q_0`$ gives about $`0.763423`$. The script checks the actual value both from the transfer power and from the correctly weighted first step followed by $`Q_0`$. The values differ exactly with the future weights removed.

## Which comparison condition needs new control

Corollary 2.6 in Cycle 36 compares two side-face laws using the influence matrix $`C`$ of their single-site conditional probabilities. Integrating out the shared first terminal section now inserts $`F_h(t)`$ in the sum over its signs. In particular, for side signs $`y_0,\ldots,y_w`$, their law has weights proportional to

```math
\prod_{k=0}^{w}(1+b y_k)
\sum_{t\in\{-1,+1\}^w} F_h(t)\prod_{i=1}^{w}
(1+b t_i)(1+b^2 s_i t_i y_{i-1}y_i).
```

The finite binary spaces and their discrete metrics are unchanged. Strictly positive weights give invariant single-site heat-bath updates. Every kernel and observable on this finite space remains quasilocal, and the observable is bounded with finite coordinate oscillations. The hypothesis that needs a fresh bound is the decay of the weighted row sums of the powers of $`C`$. Cycle 36 bounded it using a nearest-neighbor matrix with at most two nonzero entries per row. That entrywise comparison fails after future weighting. The two-endpoint bounds on the perturbation vector and the observable oscillations also need replacements. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8)

The script checks the side-face sum against the full transfer for every starting configuration in the width-three example below. All changes in the table vanish when the future weights are removed. The signs held fixed in each comparison are positive.

| Exact change at width three, strength $`1/2`$, horizon one | Amount |
| --- | ---: |
| Conditional positive probability at the leftmost side face when the far-right side sign is flipped | $`972/250060085`$ |
| Same leftmost probability when the rightmost starting plaquette sign is flipped | $`972/250060085`$ |
| Conditional positive probability of the central terminal plaquette when the leftmost side sign is flipped | $`9555/31308884`$ |

In that small case, the maximum side-conditional row sum rises from $`4/19`$ to $`79807911535409419/359241485185289755`$, about $`0.222157`$. Both are below one, so the matrix-power condition holds there. The distant entry already rules out the old nearest-neighbor matrix. This computation leaves the comparison condition across all widths and horizons open.

Run the exact computation and the deliberately false check that removing the future weights gives the same two-layer marginal.

~~~text
python slab_future_weights.py
python slab_future_weights.py --require-unweighted-equivalence
~~~

The second command fails with exit status 1.
