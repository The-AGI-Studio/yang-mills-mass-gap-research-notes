# Boundary influence in a finite Z₂ gauge slab

We ask how much flipping a starting square can change the probability that a later square has sign $`+1`$. In this finite model on a $`1\times w\times L`$ strip of cubes with face weights $`1+bz`$, the sum of the largest changes over the starting squares is at most $`20/63`$ in one layer for $`0\leq b\leq1/2`$ at every width, and at most $`(1/5)(3/8)^{d-1}`$ at layer $`d`$ for $`0\leq b\leq1/4`$ at every width and length. These are bounds in lattice units for a finite $`\mathbb{Z}_2`$ gauge model. The four-dimensional theory and its mass gap are outside their scope.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution of the Millennium problem is claimed. No human mathematician has reviewed this note.

## Introduction

Comparison of conditional distributions is a way to turn local sensitivity into a bound on a marginal. Rebeschini and van Handel state the classical Dobrushin–Föllmer comparison theorem as [1, Corollary 2.6]. Here the useful distinction is between the influence matrix of *conditional* updates, to which that theorem applies, and the influence on a square when a starting sign changes. We derive two bounds for the second quantity by estimating the first. The many-layer bound uses the joint distribution with the later layers present.

Our model is a strip of unit cubes of dimensions $`1\times w\times L`$ with free sides, a fixed starting section and a free end. We define it directly in terms of face signs and cube constraints. This finite probability law is the object of the estimates.

## Model and comparison theorem

**Definition 1 (slab law).** Let $`w`$ and $`L`$ be positive integers and let $`0\leq b<1`$. Each square face has sign $`+1`$ or $`-1`$. The product of the six signs around every cube is $`+1`$. A free face with sign $`z`$ has weight $`1+bz`$, with one such weight per face. Fix the starting section to $`s=(s_1,\ldots,s_w)`$.

Write $`x_{r,i}`$ for the section face in column $`i`$ after layer $`r`$, so $`x_{0,i}=s_i`$. In layer $`r`$, write $`y_{r,0},\ldots,y_{r,w}`$ for the side faces along the width, including the two outer faces. Each cube has two other side faces, private to that cube. Let $`\mu_s`$ denote the law of the $`x`$ and $`y`$ signs after summing the private signs. Its weight, up to normalization, is

```math
\prod_{r=1}^{L}
\left[
\prod_{i=1}^{w}(1+b x_{r,i})
\prod_{j=0}^{w}(1+b y_{r,j})
\prod_{i=1}^{w}(1+b^2 x_{r-1,i}x_{r,i}y_{r,i-1}y_{r,i})
\right].
```

Indeed, if the product of the private signs is $`\sigma`$, summing them gives $`\sum_{p=\pm1}(1+bp)(1+b\sigma p)=2(1+b^2\sigma)`$. The cube constraint gives $`\sigma=x_{r-1,i}x_{r,i}y_{r,i-1}y_{r,i}`$. The factors of two cancel in the normalization.

Call $`x_{r,i}`$ and $`y_{r,j}`$ with $`r\geq1`$ the **active signs**. The starting signs are fixed. Call each factor $`1+b^2 x_{r-1,i}x_{r,i}y_{r,i-1}y_{r,i}`$ a **cube factor**. A sign that occurs in $`k`$ such factors is a $`k`$-factor sign.

This is the plaquette law of $`\mathbb{Z}_2`$ lattice gauge theory with Wilson weight $`e^{\beta z}`$ at each plaquette, where $`b=\tanh\beta`$ since $`e^{\beta z}=\cosh\beta\,(1+bz)`$. A face sign is the product of the four edge signs. In the product around a cube, each edge occurs twice. Conversely, a cube-constrained assignment is a closed two-cochain. The discrete Poincaré lemma applies to this rectangular box, so every such assignment has an edge preimage and all preimages have the same cardinality [3, Lemma 6]. Thus pushing the edge law to the plaquettes and conditioning on the starting plaquettes gives Definition 1. Small $`b`$ is the strong gauge coupling regime. We use $`b`$ as the weight parameter.

**Definition 2 (boundary influence).** For $`1\leq d\leq L`$ and $`1\leq i\leq w`$, set $`m_{d,i}(s)=\mu_s(x_{d,i}=+1)`$. Let $`s^{(j)}`$ be $`s`$ with its $`j`$th entry reversed. The quantity of interest is

```math
\alpha_i(d)=\sum_{j=1}^{w}\max_s |m_{d,i}(s)-m_{d,i}(s^{(j)})|.
```

Each maximum is taken separately before summing.

**Statement 3 (cited theorem, finite discrete specialization of [1, Corollary 2.6]).** Let $`\mu,\nu`$ be two laws on a finite product of finite spaces, with single-coordinate update rules preserving their respective laws. Denote the laws used to replace coordinate $`u`$ at configuration $`\omega`$ by $`\gamma_u(\omega)`$ and $`\widetilde\gamma_u(\omega)`$. Use total variation distance between replacement laws, normalized as $`\|\gamma-\gamma'\|_{\mathrm{TV}}=\max_A |\gamma(A)-\gamma'(A)|`$. For a sign this is the absolute difference of the probabilities of $`+1`$. It is half the signed-measure norm used in [1, p. 9]. Let $`C_{uv}`$ be the maximal change of $`\gamma_u`$ when only coordinate $`v`$ is changed, and set $`a_u=\mathbb E_\nu \|\gamma_u-\widetilde\gamma_u\|_{\mathrm{TV}}`$. Let $`\Delta_u f`$ be the maximal absolute difference of $`f`$ when only coordinate $`u`$ is changed. Write $`e_v`$ for the probability of disagreement at $`v`$ between independent draws from $`\mu`$ and $`\nu`$.

If $`C^n e`$ tends to zero coordinatewise, the comparison theorem bounds the expectation difference by $`\sum_{n\geq0}\sum_{u,v}\Delta_u f(C^n)_{uv}a_v`$. In particular, if $`C`$ is bounded entrywise by a nonnegative matrix $`B`$ whose row sums are at most $`q<1`$, and $`a`$ is bounded entrywise by $`h`$, then

```math
|\mathbb E_\mu f-\mathbb E_\nu f|
\leq\sum_{n\geq0}\sum_{u,v}\Delta_u f(B^n)_{uv}h_v .
```

For this specialization, each coordinate space with its discrete metric is Polish and the metric is continuous. The metric coupling distance is total variation, as noted on the page after Corollary 2.6. In our applications the update rules are conditional resamplings, so invariance follows by conditioning on the other coordinates. Every function and update is quasilocal on a finite product. The row bound implies $`(C^n e)_u\leq q^n`$ since $`0\leq e_v\leq1`$. Entrywise domination of all powers gives the displayed inequality.

## Two boundary estimates

**Lemma 4 (response to a reversed field).** A field $`t`$ gives a sign $`z`$ weight $`e^{tz}`$. In particular, the field $`H+K`$ gives positive-sign probability $`(1+\tanh(H+K))/2`$. Replacing the field by $`H-K`$ changes this probability by at most $`\tanh K`$ for $`K\geq0`$.

Indeed, the difference is $`\sinh(2K)/(\cosh(2H)+\cosh(2K))`$. Its denominator is smallest at $`H=0`$. A factor $`1+c z`$ with $`z=\pm1`$ contributes a field of magnitude $`K`$ with $`\tanh K=c`$.

**Theorem 5 (one layer, derived using cited Statement 3).** If $`L=1`$ and $`0\leq b\leq1/2`$, then $`\alpha_i(1)\leq20/63`$ for every column and every finite width.

The useful comparison acts on the side faces after the section faces have been summed. Drop the layer index on the side signs. Summing $`x_{1,i}`$ turns its pair of factors into $`2(1+b^3s_i y_{i-1}y_i)`$. Thus the side law is proportional to $`\prod_{k=0}^{w}(1+b y_k)\prod_{i=1}^{w}(1+b^3s_i y_{i-1}y_i)`$. The conditional probability of the positive section face at column $`i`$ is

```math
f_i^s(y)=\frac{(1+b)(1+b^2 s_i y_{i-1}y_i)}
                 {2(1+b^3 s_i y_{i-1}y_i)}.
```

The two values of this function differ by $`\delta_b=b^2/(1+b^2+b^4)`$, obtained by substituting $`s_i y_{i-1}y_i=\pm1`$ and subtracting. Its only nonzero coordinate oscillations are $`\delta_b`$ at $`i-1`$ and $`i`$ when $`b>0`$.

By Lemma 4, the influence between adjacent side coordinates is at most $`b^3`$. Nonadjacent entries vanish. The resulting majorizing matrix $`B`$ has row sums at most $`2b^3`$. Reversing $`s_j`$ reverses one bond, so the discrepancy bound $`h^{(j)}`$ is $`b^3`$ at its two endpoints and zero elsewhere. Consequently $`\sum_j h^{(j)}`$ is at most $`2b^3`$ at each coordinate. Write $`\lambda_s`$ for the displayed marginal law of the side signs, so $`m_{1,i}(s)=\mathbb E_{\lambda_s} f_i^s`$. For $`t=s^{(j)}`$,
```math
|m_{1,i}(s)-m_{1,i}(t)|\leq
|\mathbb E_{\lambda_s} f_i^s-\mathbb E_{\lambda_t} f_i^s|
+\mathbb E_{\lambda_t}|f_i^s-f_i^t|.
```
The last term is at most $`\delta_b`$ for $`j=i`$ and zero otherwise. Statement 3 with $`\mu=\lambda_s`$ and $`\nu=\lambda_t`$ bounds the first term by $`\sum_{n\geq0}\sum_{u,v}\Delta_u f_i^s(B^n)_{uv}h_v^{(j)}`$. Summing the uniform bounds over $`j`$ uses $`\sum_j h_v^{(j)}\leq2b^3`$ at each $`v`$ and $`\sum_u\Delta_u f_i^s=2\delta_b`$. The row sums of $`\sum_{n\geq0} B^n`$ are at most $`1/(1-2b^3)`$. All these bounds are independent of $`s`$, so they still hold with the separate maxima taken before summation. This gives

```math
\alpha_i(1)\leq \delta_b\left(1+\frac{4b^3}{1-2b^3}\right)
=\frac{b^2}{1+b^2+b^4}\frac{1+2b^3}{1-2b^3}\leq\frac{20}{63}.
```

Both factors on the right increase up to $`b=1/2`$. For the first, the derivative of $`t/(1+t+t^2)`$ with respect to $`t=b^2`$ is $`(1-t^2)/(1+t+t^2)^2`$. The second is increasing in $`2b^3`$. At the endpoint the factors are $`4/21`$ and $`5/3`$.

**Theorem 6 (all layers retained, derived using cited Statement 3).** For $`0\leq b\leq1/4`$ and $`1\leq d\leq L`$, every finite width and length satisfy $`\alpha_i(d)\leq (1/5)(3/8)^{d-1}`$.

Use the joint law of Definition 1. Every active sign belongs to at most two cube factors. A cube factor has at most three other active signs, and two distinct active signs share at most one factor. By Lemma 4, $`C`$ is bounded by the matrix $`B`$ with entry $`b^2`$ for a pair sharing a factor and zero otherwise. Its row sums are at most $`6b^2`$. Changing a starting sign again changes one factor, this time in layer one and containing three active signs. A pointwise discrepancy bound for that flip is $`b^2`$ at these signs and zero elsewhere. Summed over all starting flips, the bound is at most $`2b^2`$ at any coordinate in the first layer and zero elsewhere.

Each step of the matrix $`B`$ moves at most one layer. From a target in layer $`d`$, the terms with $`n<d-1`$ in Statement 3 therefore make no contribution. Take $`f`$ to be the indicator of the positive target sign. Its only nonzero oscillation is one at the target. Sum the remaining row bounds, which again are independent of $`s`$:

```math
\alpha_i(d)\leq\sum_{n\geq d-1}2b^2(6b^2)^n
=\frac{2b^2(6b^2)^{d-1}}{1-6b^2}
\leq\frac15(3/8)^{d-1}.
```

Here the zeroth power is one. The last inequality uses $`6b^2\leq3/8`$ and $`2b^2/(1-6b^2)\leq1/5`$. The argument applies to each finite slab with its free end and the given weights.

## Two examples

**Example 7 (exact hand calculation, one cube).** At $`w=L=1`$ and $`b=1/2`$, the influence is $`16/341`$.

The four side signs have weighted product mean $`b^4`$ before the output weight is included. Summing them leaves output weight $`(1+bx)(1+b^4 s x)`$. Hence $`m_{1,1}(s)=(1+b)(1+b^4s)/(2(1+b^5s))`$. At $`b=1/2`$ the probabilities are $`17/22`$ and $`45/62`$, with difference $`16/341`$.

**Proposition 8 (failure of the joint comparison at $`b=1/2`$ using the finite vector in the appendix).** At $`w=2`$, $`L=4`$ and $`b=1/2`$, the joint single-site matrix fails the vanishing-powers hypothesis of Statement 3.

Here a one-factor sign has coefficient $`4/21`$ for every active neighbor, and a two-factor sign has coefficient $`3/13`$. To verify this, write $`P(t)=(1+\tanh t)/2`$, take $`\tanh H=1/2`$ and $`\tanh K=1/4`$, and compare $`P(H+K)`$ with $`P(H-K)`$ for one factor. For two factors the other factor contributes $`+K`$ or $`-K`$. The two cases give $`P(H+2K)-P(H)=1/7`$ and $`P(H)-P(H-2K)=3/13`$. Each pair of factors at the updated sign has disjoint sets of other active signs, so both background signs can be realized for each fixed starting section. Other matrix entries are zero.

The appendix gives a positive integer vector $`v`$ with $`(273C)v\geq (400/399)273v`$. The law at $`b=1/2`$ has full support, so the independent-draw disagreement vector $`e`$ has all entries positive. It dominates some positive multiple of $`v`$. Applying $`C^n`$ preserves this inequality and multiplies that lower bound by at least $`(400/399)^n`$. It follows that the vanishing-powers hypothesis fails. This example leaves decay by other comparison matrices or other updates open.

## What remains

**Question 9 (open).** Can one control analogous influences in slabs with a thicker cross section, or outside the ranges of $`b`$ in Theorems 5 and 6? The estimates concern $`\mathbb{Z}_2`$, a three-dimensional slab one cube thick, and small $`b`$ in lattice units. The Clay problem asks for a nontrivial quantum Yang–Mills theory on four-dimensional Euclidean space for every compact simple gauge group, with the required axiomatic properties and a positive mass gap [2, §4]. Changing gauge group and dimension, obtaining estimates along a continuum coupling trajectory, constructing the limiting theory and retaining decay in physical units all lie outside these estimates.

For a correction, give the repository revision, statement number and the first step or hypothesis that fails. [Report an error](https://github.com/The-AGI-Studio/yang-mills-mass-gap-research-notes/issues)

## References

1. P. Rebeschini and R. van Handel, *Comparison Theorems for Gibbs Measures*, Journal of Statistical Physics 157 (2014), 234–281. We use Corollary 2.6 of the [authors’ preprint, PDF pp. 8–9](https://arxiv.org/pdf/1308.4117v1#page=8).
2. A. Jaffe and E. Witten, *Quantum Yang–Mills Theory*, Clay Mathematics Institute official problem description, [§4, PDF p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6).
3. M. P. Forsström, *Decay of Correlations in Finite Abelian Lattice Gauge Theories*, Communications in Mathematical Physics 393 (2022), 1311–1346. [Section 2.1.9, Lemma 6](https://link.springer.com/content/pdf/10.1007/s00220-022-04391-0.pdf#page=9).

## Appendix. How the computations were checked

For Proposition 8, use layer order, with coordinates $`(x_{r,1},x_{r,2},y_{r,0},y_{r,1},y_{r,2})`$ within each layer. The vector in these four groups is $`(63,63,19,37,19)`$, $`(95,95,45,89,45)`$, $`(84,84,50,100,50)`$ and $`(35,35,35,68,35)`$. To compute $`(273C)v`$ in a row, sum the weights of all other active signs sharing a cube factor with that coordinate. Multiply the sum by 52 for a one-factor sign or 63 for a two-factor sign. Subtracting $`273v`$ gives the four groups below. The smallest ratio $`(Cv)_u/v_u`$ is $`400/399`$.

~~~text
756  756  13   231  13
1218 1218 559  1281 559
1197 1197 858  1554 858
169  169  169  840  169
~~~

Run these commands from a checkout of the whole repository. The Python scripts also load `plaquette_width.py`, `slab_future_weights.py`, `slab_tuning.py`, `wide_slab_tuning.py` and `width_three_blocks.py`. They use Python 3.13.13 and exact rational arithmetic. The first command should print `analytic bound 20/63` and the third `minimum integer margin 13`. The second asks for contraction at $`w=5`$, $`b=31/32`$ and must stop with `the coupled width-five influence sum exceeds one`. The fourth asks for contraction at $`w=2`$, $`L=4`$, $`b=1/2`$ and must stop with `the half-strength comparison condition fails`. An import error or any other error fails the replay.

The Lean files use Lean 4.8.0. In plaquette_influence.lean, [weakBelowAnalyticBound](https://github.com/The-AGI-Studio/yang-mills-mass-gap-research-notes/blob/65d651302e295a2be8fab216ac9517eadf78f668/plaquette_influence.lean#L52) checks the weak finite rows and `strongViolatesContraction` checks the strong control. In `joint_slab_comparison.lean`, [halfStrengthCoefficients](https://github.com/The-AGI-Studio/yang-mills-mass-gap-research-notes/blob/65d651302e295a2be8fab216ac9517eadf78f668/joint_slab_comparison.lean#L89) checks $`4/21`$, $`1/7`$ and $`3/13`$, [halfStrengthFailure](https://github.com/The-AGI-Studio/yang-mills-mass-gap-research-notes/blob/65d651302e295a2be8fab216ac9517eadf78f668/joint_slab_comparison.lean#L104) and [halfStrengthFailureMargin](https://github.com/The-AGI-Studio/yang-mills-mass-gap-research-notes/blob/65d651302e295a2be8fab216ac9517eadf78f668/joint_slab_comparison.lean#L108) check the finite vector calculation, and `weakConstants` checks $`3/8`$ and $`1/5`$. Theorem 5 and Theorem 6 are analytic derivations in this note. The Lean files replay the specified arithmetic and print their axiom dependencies. The six declarations in the one-layer file depend on propext. In the joint-law file, halfStrengthCoefficients and weakConstants depend on propext, and the other five declarations have empty axiom lists.

~~~sh
python -B plaquette_influence.py
python -B plaquette_influence.py --require-strong-contraction
python -B joint_slab_comparison.py
python -B joint_slab_comparison.py --require-half-contraction
lean plaquette_influence.lean
lean joint_slab_comparison.lean
~~~

[One-layer calculation](plaquette_influence.py) · [Joint-law calculation](joint_slab_comparison.py) · [One-layer Lean arithmetic](plaquette_influence.lean) · [Joint-law Lean arithmetic](joint_slab_comparison.lean)
