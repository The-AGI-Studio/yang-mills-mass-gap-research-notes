# Cycle 24. Local plaquettes in a three-dimensional slab

We tested two square faces at opposite ends of a narrow three-dimensional model and asked whether the slow error from the torus came back. The error still shrank exponentially when we used the same tuning rule, and differences of side faces gave zero covariance. This result concerns a finite lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation.** [Local plaquettes on the torus](cycle-22.md) · [Exact slab calculation](slab_tuning.py)

## Local cube constraints

Use an open $`1\times1\times L`$ chain of cubes with $`\mathbb{Z}_2`$ link signs. The plaquettes are the $`L+1`$ cross sections and the four side faces of each cube, for $`5L+1`$ in total. The product of the six faces of each cube is $`1`$ because each edge in that product occurs twice. Fix the vertical links to $`1`$ by a vertex gauge transformation, then fix three of the four bottom perimeter links to $`1`$. The bottom cross-section sign and the successive side-face signs now determine the remaining horizontal links. The resulting cross sections obey the cube constraints, and every allowed face assignment gives one representative. The number of original link assignments per representative is constant because the stabilizer of a link configuration on this connected graph consists of the two constant vertex gauges.

Write $`S_i`$ for the sign of cross section $`i`$. A face of sign $`s`$ has weight $`1+bs`$ for $`0\le b<1`$. The sum over a cube's four side faces with product $`S_iS_{i+1}`$ is a constant times $`1+b^4S_iS_{i+1}`$. Thus the cross sections have the exact weight

```math
\prod_{i=0}^{L}(1+bS_i)\prod_{i=0}^{L-1}(1+b^4 S_iS_{i+1}).
```

The face weights favor positive signs. They remain in the model when the sides are summed out and matter for the decay bound.

## Uniform decay under tuning

Index rows and columns by signs $`+1,-1`$, and use $`A_{s,t}=(1+bt)(1+b^4st)`$ and $`D=\mathrm{diag}(1+b,1-b)`$. The unnormalized endpoint table is $`J=DA^L`$, with total weight $`Z`$ equal to the sum of its entries. The endpoint covariance is $`4\det(J)/Z^2`$, by the two-by-two covariance identity. The all-positive path alone contributes $`(1+b)[(1+b)(1+b^4)]^L`$ to $`Z`$. Using $`\det(A)=4b^4(1-b^2)`$ gives

```math
0\le \mathrm{Cov}(S_0,S_L)\le
4\frac{1-b}{1+b}
\left[\frac{4b^4}{(1+b^4)^2}\frac{1-b}{1+b}\right]^L.
```

For $`b\ge1/4`$, the first factor inside brackets is at most one and the second at most $`3/5`$. Any change between two such values has absolute covariance error at most $`(12/5)(3/5)^L`$, since both covariances lie between zero and that upper bound. We used the tuning rule from Cycle 22 with the slab face count, $`b_L=1-1/(5L+1)`$, and compared it with $`b=1/4`$. The tuned covariance alone is bounded by $`4/(10L+1)^{L+1}`$. The exponential bound for the error therefore survives this tuning on the open slab.

## Checks and a zero control

For a matched control, take the difference of two side faces on the first cube and the same kind of difference on the last cube, with $`L\ge2`$. Swapping the two side faces in either cube preserves its face weights and its product constraint. Each difference has mean zero and they have zero cross-covariance. Both have positive variance for $`b<1`$. This is an exact symmetry of this one-cube-wide geometry.

On the three-cube slab there are 16 plaquettes. The tuned-minus-baseline error is about $`0.0000039962`$, below $`1/8192`$, the value obtained by substituting the slab face count into the torus-style floor $`1/(32N^2)`$. Requiring that floor for this slab fails. The calculation changes geometry and boundary conditions together, so it does not isolate the cause of the difference from the torus.

Run `python -B slab_tuning.py`. The script matches nine allowed-face sums against the transfer calculation and three unrestricted cube link sums against the allowed-face sums. It checks seven tuned lengths and six nonconstant controls with zero covariance. Add `--expect-torus-floor` to reproduce the failed floor comparison.
