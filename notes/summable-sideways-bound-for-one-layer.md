# A summable sideways bound for one free-end layer

We asked how fast the effect of a starting square would have to fall sideways for the same bound to work in every width. In this gauge model, a one-layer slab gives a geometric bound at any width, and a two-layer example shows exactly where its derivation stops. Extending that bound to longer slabs remains open, as does the continuum Yang–Mills problem.

30 November 2026. **Written one-layer derivation with exact controls.** [Width-eight measurements](starting-column-influence-at-width-eight.md) · [Recompute the controls](../computations/one_layer_spatial_bound.py)

## A sufficient sideways estimate

Use the [width-eight definition](starting-column-influence-at-width-eight.md#what-is-measured) of $`c_{ij}(d,h)`$ for a target in column $`i`$, a starting flip in column $`j`$, depth $`d`$ and $`h`$ later layers. Keep the gauge weight $`b=1/2`$ and put $`q=3/50`$.

**Sufficient condition 1.** A bound of the following form, with constants independent of all the slab dimensions, would give the [width-uniform conjecture](conjecture-for-width-uniform-boundary-decay.md):

```math
c_{ij}(d,h)\leq 4q^d\,2^{-|i-j|}.
```

There is at most one column at distance zero and at most two at each positive distance. The sum is at most $`4q^d(1+2\sum_{r\geq 1}2^{-r})=12q^d`$. This is an absolute envelope for the contribution from each starting square. Its normalization allows the sideways share to broaden as the whole effect shrinks. The width-eight grid satisfies a stronger bound without the factor four.

## The smallest depth and horizon

**Derivation 2.** In a single layer with a free end, for every width and all source and target columns,

```math
c_{ij}(1,0)\leq \frac{4}{21}\left(\frac{1}{8}\right)^{|i-j|}.
```

In particular the sum is at most $`12/49`$, independently of width, and Sufficient condition 1 holds at $`(d,h)=(1,0)`$ since $`4/21<4q`$.

To see why, write $`y_0,\ldots,y_w`$ for the side signs and $`x_i`$ for the arriving face in column $`i`$. In the [slab law](../boundary-influence-z2-slabs.md#model-and-comparison-theorem), summing the arriving faces gives the side chain with weight proportional to

```math
\prod_{k=0}^w(1+b y_k)
\prod_{k=1}^{w}(1+\gamma s_k y_{k-1}y_k),
\qquad \gamma=b^3=\frac18.
```

For one sign of mean $`u`$, adding the factor $`1+c y`$ changes its positive probability to $`(1+u)(1+c)/(2(1+uc))`$. The absolute change in probability between using $`c`$ and $`-c`$ is

```math
\frac{|c|(1-u^2)}{1-u^2c^2}\leq |c|.
```

This also bounds a conditional step in the side chain. Fix the starting signs and condition on the previous side sign. Sum over the later side signs to obtain a common positive weight at the next sign. Flipping the previous side sign changes only a factor of the displayed form, with $`|c|=\gamma`$. Thus the two conditional rows differ in their positive probability by at most $`\gamma`$. If the previous marginal probabilities differ by an amount $`a`$, the next ones differ by at most $`\gamma a`$, by the formula for a mixture of two rows.

For $`i>j`$, integrate the side signs strictly to the left of $`y_j`$. The flipped bond leaves a factor $`1+\gamma s_j M y_j`$, where $`M`$ is the mean of $`y_{j-1}`$ in the separated left chain and $`|M|\leq 1`$. Flipping $`s_j`$ therefore changes the marginal at $`y_j`$ by at most $`\gamma`$. All subsequent conditional steps are unchanged. The marginal difference at $`y_{i-1}`$ is at most $`\gamma^{i-j}`$ after $`i-j-1`$ of those steps. Given $`y_{i-1}`$, the remaining law is the same for either start. The conditional probability of $`x_i=+1`$ given its two side signs has range of length

```math
\delta=\frac{b^2(1-b^2)}{1-b^6}=\frac4{21}.
```

Indeed it is obtained by tilting the face field of mean $`b`$ by $`c=\pm b^2`$ in the two possible side products. Averaging over $`y_i`$ leaves a function of $`y_{i-1}`$ whose range has length at most $`\delta`$. The effect on the target probability is therefore at most $`\delta\gamma^{i-j}`$. Reflecting the chain gives the bound for $`i<j`$.

For $`i=j`$, temporarily remove the cube factor in column $`i`$ and sum the other arriving faces. The side law is then independent of $`x_i`$. Restoring that factor and summing the sides gives the weight $`(1+bx_i)(1+b^2s_i M x_i)`$, with $`M`$ the mean of $`y_{i-1}y_i`$ in the law with the factor removed. Its probability change under flipping $`s_i`$ is bounded by $`\delta`$. To see this, fix $`u=b`$ in the sign formula above and use that the expression increases with $`|c|`$ up to $`b^2`$. This handles the diagonal and completes the derivation. Summing at most two terms of each positive distance gives $`(4/21)(1+2/7)=12/49`$.

## Where the derivation stops

**Computation 3.** The smallest width with nonadjacent side signs is two. Fix the two starting signs positive and condition the middle side sign $`y_1`$ to be positive. With no later layer, the law of $`y_0`$ is independent of the rightmost sign $`y_2`$ given $`y_1`$. With one later layer the normalized transfer inserts the weights $`F_1=T_2\mathbf 1`$. In the order $`++,-+,+-,--`$ these weights are proportional to $`(273,255,255,241)`$, whose opposing products differ by 768. Thus the weight cannot be written as a product of one factor for each arriving sign.

Here are the exact unnormalized weights, after a common scale is removed within each value of $`h`$. The middle sign is fixed positive throughout.

| Later layers | Rightmost sign | Leftmost plus weight | Leftmost minus weight |
| ---: | --- | ---: | ---: |
| 0 | plus | 729 | 189 |
| 0 | minus | 189 | 49 |
| 1 | plus | 48681 | 12465 |
| 1 | minus | 12465 | 3193 |

At $`h=0`$ both rows give leftmost positive probability $`27/34`$. At $`h=1`$ they give $`5409/6794`$ and $`12465/15658`$. Their difference is $`1728/26595113`$, about 0.00006497. This is the first size where the nearest-neighbor side-chain step can fail with the actual free-end weights. The failure is a nonzero conditional effect across a gap, and the absolute sideways estimate in Sufficient condition 1 still needs to be tested beyond the one-layer derivation.

The exact checker tests the derived bound in 55 source-target pairs over widths one through five, reconstructs the four weights in both width-two controls, and rejects keeping the old conditional independence after adding the second layer. It checks the finite arithmetic. The arbitrary-width one-layer argument is the derivation above and awaits independent review.

~~~sh
python -B computations/one_layer_spatial_bound.py
python -B computations/one_layer_spatial_bound.py --require-nearest-neighbor-with-future
~~~
