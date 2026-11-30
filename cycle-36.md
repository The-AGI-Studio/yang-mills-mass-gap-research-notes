# Cycle 36. Sum the effects of single plaquette flips

We changed one starting square at a time in the slab model and measured the largest change it could cause in the chance of seeing a positive sign on the central square one layer later. At low interaction strength the sum was small, and a comparison argument bounds it below one at every width, while a stronger interaction took it above one at width five. This is a one-layer result for the model, and decay across many layers, the continuum limit, and the four-dimensional Yang–Mills mass gap remain open here.

30 November 2026. **Exact model computation and analytic comparison.** [Slab transfer definition](cycle-34.md) · [Reproduce the computation](plaquette_influence.py)

## The quantity under test

For a width-$`w`$ open slab, let $`m_i(s)`$ be the probability that the terminal face $`t_i`$ is positive given the starting section $`s`$, with a free terminal boundary one layer away. For the sign flip $`s^{(j)}`$ in starting column $`j`$, form

```math
I_{ij}=\max_s |m_i(s)-m_i(s^{(j)})|,\qquad \alpha_i=\sum_{j=1}^{w} I_{ij}.
```

Flipping the differing signs one by one gives $`|m_i(s)-m_i(s')|\leq\sum_{j:s_j\neq s'_j} I_{ij}`$. The row sum adds a separate worst case for every column. Those worst cases can occur in different starting configurations, so their sum can exceed one even though each change of probability is at most one.

**Dobrushin's uniqueness criterion** uses the same form of sum, with single-site conditional distributions of one Gibbs specification and total variation. Its sufficient condition is a strict bound below one on the supremum of the influence row sums. For binary signs, the total-variation distance is the absolute difference of positive-sign probabilities. Here the measured matrix compares output marginals given the starting section. We use the published comparison theorem on a different matrix, for actual single-site conditional distributions of the side-face chain below. [Dobrushin, 1968](https://www.mathnet.ru/eng/faa2795) · [Rebeschini and van Handel, Corollary 2.6 and its discussion](https://arxiv.org/pdf/1308.4117#page=8)

## Width-uniform bound at low strength

Number the cubes from $`1`$ to $`w`$. Let $`y_0,\dots,y_w`$ be the side faces along the width, including the two outer faces. Every cube has two more side faces unique to it. Write $`r_i`$ for their product. Before imposing the terminal-face weight, the side faces have product weights proportional to $`1+b y`$, so $`r_i`$ has mean $`b^2`$. The cube constraint gives $`t_i=s_i r_i y_{i-1}y_i`$. Inserting the terminal weight $`1+b t_i`$ and summing the two unique faces of each cube gives the law

```math
\nu_s(y)\ \propto\ \prod_{k=0}^w (1+b y_k)\prod_{i=1}^w(1+b^3 s_i y_{i-1}y_i).
```

For fixed $`y`$, the conditional probability of $`t_i=+1`$ is

```math
f_i^s(y)=\frac{(1+b)(1+b^2 s_i y_{i-1}y_i)}{2(1+b^3 s_i y_{i-1}y_i)}.
```

Its two values differ by $`\delta_b=b^2/(1+b^2+b^4)`$. Thus its oscillation on either side-face coordinate at the ends of bond $`i`$ is $`\delta_b`$, with zero oscillations elsewhere. Changing $`s_i`$ can change the function itself by at most $`\delta_b`$.

In the side-face law, a one-site conditional has probability of a positive sign of the form $`(1+\tanh(h))/2`$. Changing one neighboring sign or reversing one bond that meets the site replaces a field contribution $`K`$ by $`-K`$, where $`K=\mathrm{arctanh}(b^3)`$. The maximum over the remaining field of $`(\tanh(h+K)-\tanh(h-K))/2`$ is $`\tanh(K)=b^3`$, attained at $`h=0`$. The side-face influence matrix is therefore bounded entrywise by $`B`$, with $`B_{k\ell}=b^3`$ for nearest neighbors and zero elsewhere. Changing starting sign $`s_j`$ perturbs the one-site conditionals at the two ends of bond $`j`$ by at most $`b^3`$ each. Let $`d^{(j)}`$ be that two-site upper bound.

### Comparison theorem and hypotheses

Use the single-site Dobrushin comparison theorem in the form of Rebeschini and van Handel, Corollary 2.6. For laws $`\mu,\tilde\mu`$ on a product of Polish spaces with lower-semicontinuous coordinate metrics $`\eta_k`$, let $`\gamma_k(x)`$ and $`\tilde\gamma_k(x)`$ be the coordinate laws of single-site update rules preserving $`\mu`$ and $`\tilde\mu`$, respectively. Write $`d_{\eta_k}`$ for the infimum of expected $`\eta_k`$ over couplings. Define

```math
C_{k\ell}=\sup_{\substack{x\ne z\\ x_{-\ell}=z_{-\ell}}}
\frac{d_{\eta_k}(\gamma_k(x),\gamma_k(z))}{\eta_\ell(x_\ell,z_\ell)},
\qquad
u_\ell=\int d_{\eta_\ell}(\gamma_\ell(x),\tilde\gamma_\ell(x))\,\tilde\mu(dx).
```

The corollary uses the upper integral if needed. If each $`\gamma_k`$ is quasilocal and $`\sum_\ell(C^n)_{k\ell}\mathbb{E}_{\mu\otimes\tilde\mu}\eta_\ell(X_\ell,\tilde X_\ell)\to0`$ for each $`k`$, then for every bounded measurable quasilocal $`f`$ with finite coordinate oscillations,

```math
|\mu f-\tilde\mu f|\leq\sum_{k,\ell}\Delta_k f\,H_{k\ell}u_\ell,
\qquad H=\sum_{n\geq 0}C^n.
```

Here $`\Delta_k f`$ is the supremum of $`|f(x)-f(z)|/\eta_k(x_k,z_k)`$ over pairs differing only at $`k`$. In the corollary, quasilocality refers to pointwise approximation by fixing the coordinates outside an increasing finite set. [Rebeschini and van Handel, Corollary 2.6, author preprint](https://arxiv.org/pdf/1308.4117#page=8)

1. **Coordinate spaces and distances.** Each of the $`w+1`$ spaces is the finite discrete set $`\{-1,+1\}`$, hence Polish. The distance is one for differing signs and zero otherwise, so it is continuous. For this metric the coupling distance is total variation. All integrands here are measurable finite functions.
2. **Invariant local updates.** For the flip at $`j`$, take $`\mu=\nu_s`$ and $`\tilde\mu=\nu_{s^{(j)}}`$. All weights are positive for $`0\leq b<1`$. Replacing one coordinate by its conditional distribution given the others preserves its own law by conditioning. The two kernels are the respective one-site heat baths.
3. **Quasilocality and oscillations.** Each kernel depends only on the one or two neighbors of its updated site and on the fixed input signs. The observable in the comparison is $`f_i^s`$, held fixed between the two laws. It is bounded, measurable, and depends on two sites. Its oscillation on each of those coordinates is $`\delta_b`$ and all others are zero.
4. **Vanishing matrix powers.** Every row of $`C`$ has sum at most $`2b^3`$, and $`\eta_\ell\leq 1`$. The required weighted sum is at most $`(2b^3)^n`$, which tends to zero for $`0\leq b\leq 1/2`$.

For the flip at $`j`$, the averaging in $`u_\ell`$ gives $`u_\ell\leq d^{(j)}_\ell`$ because the conditional discrepancy bound holds for every configuration. Also $`H\leq D=\sum_{n\geq0}B^n`$ entrywise. The row sums of $`D`$ are at most $`1/(1-2b^3)`$. Together these give a bound on the expectation change for fixed $`f_i^s`$. The sum of $`d^{(j)}`$ over $`j`$ is at most $`2b^3`$ at each coordinate. Adding the possible direct change of $`f_i^s`$ at $`j=i`$ gives

```math
\alpha_i\ \leq\ \delta_b\left(1+\frac{4b^3}{1-2b^3}\right)
=\frac{b^2}{1+b^2+b^4}\,\frac{1+2b^3}{1-2b^3}
\ \leq\ \frac{20}{63}\qquad (0\leq b\leq 1/2).
```

Both factors increase on this interval. For the first, setting $`x=b^2`$ gives derivative $`(1-x^2)/(1+x+x^2)^2`$. The estimate covers every target column and every width under the stated one-layer weights and free end. The many-layer slab uses row normalization of a power of the transfer matrix. Iterating the one-layer row-normalized matrix would change the weights on intermediate sections, so the bound above leaves that propagation problem open.

## Exact enumeration and failing control

The script uses rational arithmetic over 30 combinations of strength and width. It checks 34,140 marginal values twice, once by normalizing the full transfer row and once by summing the two-state side chain. It then enumerates all single flips for each target, including edge targets. The strengths are $`1/4`$, $`1/2`$, $`3/4`$, $`7/8`$, $`15/16`$, and $`31/32`$, and the widths are one, three, five, seven, and nine.

| Case | Sum of maximal flip effects |
| --- | ---: |
| Coupled, width three, central column, $`b=1/2`$ | $`2557071/38657263 \approx 0.066147`$ |
| Largest tested row for $`b=1/4`$ or $`1/2`$ | $`0.069426`$ |
| Coupled, width five, central column, $`b=31/32`$ | $`1.108057`$ |
| Independent strips, every width tested, $`b=31/32`$ | $`968381956096/4861454283521 \approx 0.199196`$ |

At strength $`31/32`$ and width five, the central influence coefficients in width order are approximately $`0.112640,\ 0.280184,\ 0.322409,\ 0.280184,\ 0.112640`$. Each strictly exceeds, respectively, $`11/100,\ 28/100,\ 32/100,\ 28/100,\ 11/100`$. Their sum exceeds $`11/10`$. The same strength in independent strips has zero off-diagonal coefficients by factorization. In the coupled model, failure of this sufficient test leaves open other contraction bounds, including bounds that use the actual configuration of disagreements.

Run the exact computation with Python 3.

```text
python plaquette_influence.py
```

The deliberately false requirement that the stronger coupled slab contracts by this test fails with exit status 1.

```text
python plaquette_influence.py --require-strong-contraction
```
