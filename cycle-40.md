# Cycle 40. Keep later layers in the slab comparison

We tested how far a change to a starting square can reach when all the later layers of the slab model are kept in the calculation. For weak interactions the comparison gives a decay bound for slabs of any width and length, while at strength one half the comparison condition itself fails in a slab two cubes wide and four layers long. These are results for the model, and the continuum limit and the four-dimensional Yang–Mills mass gap remain open.

30 November 2026. **Exact model computation and analytic comparison.** [Future weights in the projected model](cycle-38.md) · [Reproduce the exact comparison](joint_slab_comparison.py)

## The local law with later layers kept

Take an open slab of width $`w`$ and length $`L`$ with a fixed starting section $`x_{0,i}=s_i`$ and a free end. Keep the section signs $`x_{r,i}`$ for layers $`1\leq r\leq L`$ and columns $`1\leq i\leq w`$. Keep the shared and outer side signs $`y_{r,j}`$ for $`0\leq j\leq w`$ in each layer. Sum just the two private side faces of each cube. Their product has mean $`b^2`$ in the product face weights, so the cube constraint leaves this joint weight, up to a constant.

```math
\prod_{r=1}^{L}
\left[
\prod_{i=1}^{w}(1+b x_{r,i})
\prod_{j=0}^{w}(1+b y_{r,j})
\prod_{i=1}^{w}(1+b^2 x_{r-1,i}x_{r,i}y_{r,i-1}y_{r,i})
\right].
```

Every term is positive for $`0\leq b<1`$. Marginalizing the side signs gives the section transfer used in Cycle 38. Four small joint enumerations match the corresponding normalized transfer powers exactly, including the two-layer probability $`3835/5019`$ in Cycle 38.

## A bound uniform in width and length at weak strength

Each active sign belongs to at most two cube factors, and each factor meets at most three other active signs. Two different signs share at most one factor. Write $`C`$ for the influence matrix of the single-site conditional probabilities. Flipping another sign that shares a factor reverses one conditional field with magnitude $`K`$, where $`\tanh K=b^2`$. The maximum change of the positive-sign probability under such a field reversal is $`\tanh K=b^2`$. Thus $`C`$ is dominated entry by entry by the fixed matrix $`B`$ with entry $`b^2`$ for adjacent active signs in a cube factor and zero otherwise. Its maximum row sum is at most $`6b^2`$.

Use the same comparison theorem as Cycle 36. Finite binary coordinate spaces with their discrete metrics satisfy the metric hypotheses. For each initial section, the single-site update by the conditional law preserves the positive joint law. The kernels and the target-sign indicator are quasilocal on this finite space, and the indicator's coordinate oscillation is one at the target and zero elsewhere. The remaining hypothesis is that the weighted rows of $`C^n`$ tend to zero. It follows here from $`6b^2<1`$ since the coordinate metrics are bounded by one. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8)

A flip of $`s_j`$ changes one first-layer factor. The resulting discrepancy of the conditional probabilities is bounded by $`b^2`$ at its three active signs, and by zero elsewhere. Adding these upper-bound vectors over all starting flips gives entries at most $`2b^2`$, supported in the first layer. A matrix step crosses at most one layer. For a target in layer $`d`$, the sum of maximal single-flip effects, $`\alpha_i(d)`$, is bounded by the following geometric tail.

```math
\alpha_i(d)\leq \frac{2b^2(6b^2)^{d-1}}{1-6b^2}
\leq \frac15 (3/8)^{d-1}\qquad (0\leq b\leq 1/4,\ 1\leq d\leq L).
```

The bound uses an upper-bound matrix and perturbation vectors independent of the initial signs. Thus taking the separate maxima for each flip before adding is valid. The estimate is in lattice layers for the stated slab and free end.

## Where the single-site comparison fails at strength one half

At $`b=1/2`$ the coefficients can be obtained exactly. With $`H=\frac12\log((1+b)/(1-b))`$, $`K=\frac12\log((1+b^2)/(1-b^2))`$ and $`P(u)=(1+\tanh u)/2`$, changing a neighbor of a site in one cube factor changes its conditional probability by $`P(H+K)-P(H-K)=4/21`$. For a site in two factors the larger of the two differences is $`P(H)-P(H-2K)=3/13`$, compared with $`P(H+2K)-P(H)=1/7`$. The active neighbor sets of the two factors are disjoint and their signs can realize both cases. These entries are exact, with zero for pairs that share no factor. The script also enumerates conditional neighborhoods for all-positive input and for a flipped first starting sign.

Let $`M=273 C`$, so the two nonzero coefficients are $`52`$ and $`63`$. A positive integer vector $`v`$ with $`Mv<273v`$ in every coordinate implies a strict contraction in the norm with weights $`v`$. The script checks such certificates for every rectangle of fewer than eight cubes, and for three of the four rectangles with eight cubes. A plain row sum already reaches $`15/13`$ at width one and length two, where the weighted comparison still contracts with factor at most $`52/63`$.

At width two and length four, a positive integer vector instead gives $`Mv>273v`$ at all 20 active signs. The smallest integer margin is $`13`$, and the smallest ratio of the two sides is about $`1.002506266`$. For any two fixed starting sections the corresponding independent product of the two positive laws gives strictly positive expected disagreement in every coordinate. That disagreement vector dominates a positive multiple of $`v`$. Applying powers of $`C`$ preserves this lower bound. The weighted rows in the theorem therefore fail to vanish in this rectangle, which is the smallest by cube count at the specified strength. The comparison failure leaves open decay via a different estimate or a different choice of updates.

Run the exact check and the deliberately false requirement of a strict contraction at strength one half.

~~~text
python joint_slab_comparison.py
python joint_slab_comparison.py --require-half-contraction
~~~

The second command exits with status 1.
