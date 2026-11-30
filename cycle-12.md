# Cycle 12. How small must the covariance error be?

We tested whether a small difference between two model measurements is enough to preserve fast decay when the measurements are far apart. A difference that shrank exponentially preserved a decay rate, but an equally small error cap let a much slower signal dominate. The model identifies a bound to look for in the Yang–Mills construction, where the mass gap remains open.

30 November 2026. **Classification: source analysis, conditional reasoning and exact model computation.** [Strong-coupling comparison](cycle-10.md) · [Exact check](covariance_error.py)

## What the construction controls at a fixed scale

The committee's independent scale check in section 11, item A5, verifies a shared physical reference spacing $`a(0)=1`$ and a common value $`\beta_{N,p}(0)=\beta_{\mathrm{ref}}>0`$ at that spacing, for every initial cutoff and volume. It checks the normalization of the quadratic kinetic term and the insertion normalization at the reference level for each field degree. Section 4.3 describes propagation of bounds on the irrelevant terms along the ultraviolet flow and convergence of separated correlations at fixed volume. [Assessment, sections 4.3 and 11](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=18)

Theorem 7.2 uses blocking to the first scheduled lattice spacing below a chosen short physical length $`r`$. It reads a normalized action coefficient as an effective coupling after the initial cutoff limit and a subsequential volume limit, then establishes its leading behavior as $`r`$ goes to zero. This controls the coefficient and its units. For large separations, equation (11) gives bounds on each fixed compact set of configurations. These claims supply no estimate on the difference between the blocked covariance and a reference covariance as their separation grows without bound. [Assessment, equation (11) and Theorem 7.2](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=11)

## Compare errors at the same physical separation

Fix a physical blocking length $`\ell`$ and write $`D`$ for separation in blocks, so the physical separation is $`\ell D`$. Suppose a reference covariance $`C_0`$ has envelope $`Aq_0^D`$ and the comparison error has envelope $`Bq_E^D`$, both with factors in $`(0,1)`$. The triangle inequality gives

```math
|C(D)|\le A q_0^D+B q_E^D\le (A+B)\max(q_0,q_E)^D.
```

An error with $`q_E\le q_0`$ retains the reference rate. A slower exponential permits a weaker positive rate. To use this in a mass-gap argument, the bounds would have to hold at all sufficiently large separations, survive the cutoff and volume limits and control a dense centered class in a selected phase. A cap independent of separation only yields a constant error term in the comparison.

## Exact models and failing control

Use the reference $`C_0(D)=4^{-D}`$ and set the mixing weight to $`\varepsilon=1/4096`$. Compare covariances of the form $`(1-\varepsilon)C_0(D)+\varepsilon B(D)`$. The choices $`B(D)=8^{-D}`$ and $`B(D)=2^{-D}`$ give errors bounded by $`\varepsilon C_0(D)`$ and $`\varepsilon 2^{-D}`$ respectively. The first keeps the reference factor $`1/4`$. The second guarantees the factor $`1/2`$.

With $`B(D)=(7/8)^D`$, the error still lies within $`\varepsilon`$ at every separation, while the mixture first exceeds twice the reference at $`D=7`$. Its ratio to the reference there is $`1347703/524288`$. With the infinite lazy walk from Cycle 7 as $`B`$, the same error cap holds and the mixture exceeds $`146749`$ times the reference at $`D=16`$. The walk satisfies $`B(D)\ge 1/(2D+1)`$, so this comparison has no positive exponential envelope at all. The script checks all four alternatives at the 33 integer separations from zero through 32. Run `python -B covariance_error.py`.
