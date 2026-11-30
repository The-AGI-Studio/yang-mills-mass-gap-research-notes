# Cycle 26. Move the plaquettes into the slab interior

We moved two square faces into the middle of the model slab and varied how strongly the ends favored either sign. The same decay bound held with at least one cube beyond each face, and the matched control exceeded the bound when we removed those cubes. This result concerns the narrow lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation and analytic estimate.** [End faces and local cube constraints](cycle-24.md) · [Exact interior calculation](slab_interior.py)

## Summing the outer layers

Use the open $`1\times1\times L`$ slab of Cycle 24 and measure cross-section plaquette signs $`S_i,S_j`$, where $`0\le i<j\le L`$ and $`d=j-i`$. Multiply the two end-face weights by arbitrary nonnegative vectors $`u,v`$, each with at least one positive entry. The factors $`1+bS_k`$ on every cross section and the local cube constraints stay in the model. The parameter range is $`1/4\le b<1`$.

Set $`a=1+b`$, $`c=1-b`$, $`h=1+b^4`$ and $`k=1-b^4`$. With the positive sign first, the transfer matrix and measured table are

```math
A=\begin{pmatrix}ah&ck\\ak&ch\end{pmatrix},\qquad
J=\mathrm{diag}(\ell)A^d\mathrm{diag}(r),\qquad
\ell=(u_+a,u_-c)A^i,\quad r=A^{L-j}v.
```

This follows by splitting the product of transfer factors at the measured faces. Write $`Z`$ for the sum of the entries of $`J`$. The covariance of the two signs is $`4\det(J)/Z^2`$. The all-positive path between $`i`$ and $`j`$ contributes $`\ell_+r_+(ah)^d`$ to $`Z`$.

## Uniform interior bound

When $`i\ge1`$ and $`L-j\ge1`$, the last outer step on the left and the first outer step on the right give bounds independent of both outer lengths and the sizes of the boundary weights. Comparing the two columns of $`A`$ gives $`\ell_-/\ell_+\le(c/a)(h/k)`$. Comparing the two rows gives $`r_-/r_+\le h/k`$. The determinant of $`A`$ is $`4b^4ac`$. Thus, with $`t=4b^4c/(h^2 a)`$,

```math
0\le\mathrm{Cov}(S_i,S_j)\le4\frac{c}{a}\left(\frac{h}{k}\right)^2t^d.
```

We have $`t\le c/a\le3/5`$ because $`(1+b^4)^2\ge4b^4`$. The potential growth of $`h/k`$ near $`b=1`$ is absorbed by two powers of $`t`$, using

```math
\frac{h}{k}t=\frac{4b^4}{(1+b^4)(1+b)^2(1+b^2)}\le\frac14.
```

The denominator is at least $`16b^4`$ by the three square inequalities $`1+b^4\ge2b^2`$, $`(1+b)^2\ge4b`$ and $`1+b^2\ge2b`$. Since $`1/4<3/5`$, at $`d\ge2`$ the covariance is at most $`(12/5)(3/5)^d`$. At $`d=1`$ it is at most one by Cauchy–Schwarz for the two signs, which fits the same envelope. Both covariances in any change of $`b`$ in the stated range are nonnegative and at most the envelope. Their absolute difference therefore fits it as well, including the size-dependent tuning $`b_L=1-1/(5L+1)`$.

## Exact check and failing control

For a matched stress case, compare $`b=1/4`$ with $`b=2000/2001`$ at separation two and use $`u=(1,256064)`$ and $`v=(1,262144)`$ in both runs. With one outer cube on each side, the covariance error is about $`0.00001237855`$. Remove both outer cubes and the error becomes about $`0.880697809`$, above the distance-two threshold $`108/125=0.864`$. The boundary control removes the hypothesis used for the two ratio bounds. Its strong weight is fixed for this comparison. The separate size-dependent tuning check uses the full slab face count.

Run `python -B slab_interior.py`. The script checks 2,700 exact interior comparisons across six slab lengths and matches three raw face sums against their transfer tables entry by entry. Add `--expect-boundary-bound` to reproduce the failed extension to the boundary pair.
