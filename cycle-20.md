# Cycle 20. Winding-loop decay on a gauge torus

We closed the open direction of the model cylinder and tested whether the winding-loop error still shrinks when two strips connect the loops. It still shrank at fixed interaction strengths, with a larger bound, but it stayed large when the interaction strength grew with the size of the torus. This result concerns a two-dimensional lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation.** [Open-cylinder calculation](cycle-18.md) · [Exact torus check](torus_winding.py)

## Closing the cylinder

The assessed four-dimensional construction starts from Wilson lattice gauge theory on a discrete torus. Cycle 18 used a two-dimensional cylinder, open in the direction separating the loops. Here we close that direction and keep the two-dimensional group and observable of Cycle 18. [Committee assessment, Section 4](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=5)

On a torus of width $`w\ge3`$ and length $`T\ge3`$, the product of all plaquettes is $`1`$. One way to see the complete law is to fix all longitudinal links to $`1`$ except on the seam where the ends meet, and fix all but one horizontal link on layer zero to $`1`$. The plaquettes off the seam set the remaining horizontal links. The seam plaquettes then set the successive seam links from one free seam sign. The total-product constraint is exactly the consistency condition when this recursion closes. There are two freely chosen winding signs and a fixed number of original link configurations for each representative. The local action depends only on plaquettes, so both winding signs are uniform and the plaquettes have the law of independent signs of mean $`b`$ conditioned on their total product being $`1`$.

The winding loops have zero means. Their product is the product of the plaquettes on either of the two strips between the loops. Write $`d`$ for the shorter distance between layers and $`m=wd`$, $`n=w(T-d)`$ for the two strip areas, with $`m\le n`$. Multiplying by the indicator of the total-product constraint, as in the periodic chain, gives

```math
C_b(m,n)=\frac{b^m+b^n}{1+b^{m+n}},\qquad
0\le C_b(m,n)-b^m\le b^n\quad (0\le b\le1).
```

The expression $`(x+y)/(1+xy)`$ is nondecreasing in both variables on $`[0,1]`$, so changing $`b=1/4`$ to $`b=1/2`$ increases the covariance. Because $`n\ge m`$, that increase is at most $`2\cdot2^{-m}`$, with a constant independent of the torus size. For width three and length four at separation two, both areas are six. The change is $`2113921152/68736258049`$, above the cylinder bound $`1/64`$ and below the torus bound $`1/32`$. For equal areas tending to infinity, the change divided by $`2^{-m}`$ tends to two.

## A local interaction whose strength grows with size

On the sequence $`w=3`$, $`T=2d`$, $`d\ge2`$, let the new plaquette mean be $`b_m=1-1/(2m)`$ while keeping the original mean $`1/4`$. This is a local change on each torus with no common upper bound on $`b_m`$ strictly below one. Bernoulli's inequality gives $`b_m^m\ge1/2`$, and the baseline is at most $`2\cdot4^{-m}\le1/32`$. Hence the error is always at least $`15/32`$. At area six the tuned error is $`1828858412180832256/2084963360096846897`$, far above $`1/32`$. This control tests the loss of a uniform coupling bound in the model. The four-dimensional construction has its own coupling tuning and its own local observables.

Run `python -B torus_winding.py`. It enumerates conditioned plaquettes at both fixed couplings, checks the full link sum on the smallest torus, and checks six exact values for the tuned control. Add `--expect-tuned-decay` to reproduce the failure of the fixed-coupling envelope in the tuned example.
