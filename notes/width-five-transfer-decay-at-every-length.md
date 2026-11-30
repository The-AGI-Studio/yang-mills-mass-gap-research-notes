# Boundary influence at every length in the width-five slab

We tested whether changing the starting signs still has a rapidly shrinking effect when the slab is made arbitrarily long. In this width-five model, an exact calculation on 18 layers gives a decay bound that works however many layers follow the square we measure. The bound applies to this fixed-width lattice model and leaves width-independent decay and the continuum Yang–Mills problem open.

30 November 2026. **Exact finite certificate with a written derivation.** An independent AI reviewer passed the width-five every-length argument at [revision 5055d6c](https://github.com/The-AGI-Studio/yang-mills-mass-gap-research-notes/blob/5055d6c65504e7a800c9b72152e0244b2e472ca1/notes/width-five-transfer-decay-at-every-length.md). No human mathematician has reviewed it. [Four-layer observations](direct-boundary-influence.md) · [Reproduce the certificate](../computations/width_five_transfer_decay.py)

## 1. Statement and normalization

Keep the five-column [gauge slab](../boundary-influence-z2-slabs.md#model-and-comparison-theorem) at strength $`b=1/2`$, with free sides, fixed starting section and any length $`L\geq1`$. Let $`T`$ be the positive transfer matrix on the 32 sign sections. For a matrix $`A`$ and positive final weights $`g`$, define the row-normalized transfer

```math
K_{A,g}(s,t)=\frac{A(s,t)g(t)}{(Ag)(s)}.
```

For depth $`1\leq d\leq L`$, put $`g=T^{L-d}\mathbf{1}`$ for a free end. If $`f_i`$ indicates a positive sign in column $`i`$, its probability at depth $`d`$ from start $`s`$ is $`(K_{T^d,g}f_i)(s)`$. The bound below allows any strictly positive vector $`g`$ at the measured depth. Write $`s^{(j)}`$ for the start with its $`j`$th sign flipped, and use the same summed influence as in the [four-layer calculation](direct-boundary-influence.md).

**Estimate 1 (deduced from the finite certificate below).** Put $`q=3/50`$. For each column and every permitted $`L,d`$,

```math
\sum_{j=1}^{5}\max_s
\left|(K_{T^d,g}f_i)(s)-(K_{T^d,g}f_i)(s^{(j)})\right|
\leq 8q^d.
```

This gives a geometric envelope as depth increases. Whether each successive influence is at most $`q`$ times its predecessor remains open here.

## 2. A bound that keeps the later layers

**Derivation 2.** For two rows $`s,s'`$ of a positive matrix $`A`$, let $`R`$ be the maximum divided by the minimum of $`A(s,t)/A(s',t)`$ over columns $`t`$. Let $`p,p'`$ be the corresponding rows of $`K_{A,g}`$. Their likelihood ratios $`p(t)/p'(t)`$ have the same maximum-to-minimum ratio $`R`$: the column weights cancel and the row normalizers multiply every entry by the same constant.

Let $`m,M`$ be the minimum and maximum likelihood ratios. Their mean under $`p'`$ is one, so $`m\leq1\leq M`$. For $`M>m`$, the positive part of $`x-1`$ lies below its endpoint chord on $`[m,M]`$. Its mean under $`p'`$ is the total variation distance of the two rows, which is therefore at most

```math
\frac{(1-m)(M-1)}{M-m}
=\frac{R+1-Rm-1/m}{R-1}
\leq\frac{\sqrt R-1}{\sqrt R+1}.
```

The last inequality uses $`Rm+1/m\geq2\sqrt R`$. At $`R=1`$ the rows agree. Thus the rational test $`R\leq((1+a)/(1-a))^2`$ bounds row total variation by $`a`$ for every $`g>0`$ when $`0<a<1`$. The difference of expectations of any real function of the final section is at most the row distance times the function's oscillation, its maximum minus its minimum. The largest row distance therefore bounds the contraction of oscillation. [Gaubert and Qu, equations (1) and (4)](https://www.cmap.polytechnique.fr/~gaubert/PAPERS/GaubertQuIEOTD14QuFinal.pdf#page=1)

**Computation 3.** The exact tests use all row pairs for 18 steps and the single-sign pairs for every shorter transfer.

| Transfer power | Row pairs | Total variation bound for every positive final weight |
| --- | --- | --- |
| 18 | All 496 unordered pairs | $`q^{18}`$ |
| 1 through 17 | All 80 unordered single-flip pairs at each power | $`(8/5)q^r`$ at power $`r`$ |

The largest 18-step cross-ratio is attained between the all-plus and all-minus rows, using the all-plus and all-minus columns as extrema. The resulting total variation bound from Derivation 2 is between $`0.999q^{18}`$ and $`q^{18}`$.

**Deduction 4.** For positive matrices $`A,B`$, summing over the intermediate section gives $`K_{AB,g}=K_{A,Bg}K_{B,g}`$. Write $`d=18k+r`$ with $`0\leq r<18`$. Take the first $`r`$ steps together and the remaining steps in groups of 18. Each later group contracts oscillation by at most $`q^{18}`$, using the final weights passed back from subsequent groups. The indicator at depth $`d`$ has oscillation one, so the function after back-propagation through those groups has oscillation at most $`q^{18k}`$. When $`r>0`$, changing one start bit changes its expectation by at most $`(8/5)q^r q^{18k}`$. Summing the five bounds gives Estimate 1. When $`r=0`$, any difference between starting sections is at most $`q^{18k}`$, giving the stronger bound $`5q^d`$ in this case.

## 3. Recompute the finite certificate

Encode a minus sign by a one bit. Sum over the 64 assignments of the six shared side signs. Give each plus sign weight 3 and each minus sign weight 1. In each cube compare the exclusive-or of the starting and arriving bits with the exclusive-or of the two shared side bits. The two remaining face signs have total weight 10 when these parities agree and 6 otherwise. Divide both weights by 2, giving 5 and 3. Multiply the five cube factors, the six shared side weights and the five arriving face weights, 3 for plus and 1 for minus. The sum over the shared sides gives $`T`$ up to a common factor, which cancels throughout. The checker compares these sums against all 1,024 entries of the [existing integer transfer](../plaquette_width.py).

To check the inequalities, multiply by $`T`$ to reach each successive power. For each indicated pair of rows, scan their 32 column ratios and compare the largest divided by the smallest against the squared threshold in Derivation 2. For instance, with $`A=T^{18}`$, the maximizing pair gives the rational test

```math
\frac{A(0,0)A(31,31)}{A(31,0)A(0,31)}
<
\left(\frac{50^{18}+3^{18}}{50^{18}-3^{18}}\right)^2.
```

**Controls 5.** Keeping all row pairs and shortening the group to 17 makes the cross-ratio bound exceed $`1.08q^{17}`$. The unit-prefactor variant claims the summed influence is bounded by $`q^d`$. At depth one of the four-layer free-end slab, the central value is already about 0.06754629, above 0.06. Each false variant exits with status 1.

~~~sh
python -B computations/width_five_transfer_decay.py
python -B computations/width_five_transfer_decay.py --require-seventeen-layers
python -B computations/width_five_transfer_decay.py --require-unit-prefactor
~~~

The script checks the finite inequalities. The written deduction applies them at arbitrary length. The number of section states and the certificate depend on width. Controlling this dependence and relating lattice layers to the physical continuum remain open.
