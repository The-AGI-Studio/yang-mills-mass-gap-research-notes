# Cycle 37. Lean checks the single-flip influence sums

We asked Lean to check how much separate changes to the starting squares affect one square in the next layer of the model. It confirmed that the low-strength sum is below the comparison bound and that the stronger width-five example exceeds one. These are checks on finite slabs, and decay across many layers, the continuum limit, and the four-dimensional Yang–Mills mass gap remain open here.

30 November 2026. **Machine-checked statements about an exact model.** [Cycle 36 calculation and comparison argument](cycle-36.md) · [Lean source](plaquette_influence.lean)

## What the file checks

The Lean model uses integer side-face weights and rational probabilities. A two-state sum computes the total weight of a row and the weight with the target sign fixed positive. The file checks that all denominators are positive in the two coupled examples. It takes the maximum over all starting configurations for each single flip, then sums those maxima. Arithmetic uses exact ratios throughout.

| Finite case | Checked result |
| --- | --- |
| Width three at strength $`1/2`$ | The central row is $`(792/154013,\ 3267/58483,\ 792/154013)`$. Its sum is $`2557071/38657263<20/63<1`$. |
| Width five at strength $`31/32`$ | The central row sum is strictly greater than $`11/10`$. |
| One independent strip at strength $`31/32`$ | Its one-site influence is $`968381956096/4861454283521<1`$. |

Run with Lean 4.8.0, without additional packages.

~~~text
lean plaquette_influence.lean
~~~

Lean's axiom audit reports exactly `[propext]` for all six declarations below. This is Lean's standard propositional extensionality axiom. The file adds no axioms and uses no unchecked admissions.

- `weakDenominatorsPositive`
- `strongDenominatorsPositive`
- `weakExactInfluences`
- `weakBelowAnalyticBound`
- `strongViolatesContraction`
- `independentDiagonal`

The false variant replaces only the statement of `strongViolatesContraction` by the assertion below, leaving its `decide` check in place. Lean refused it with exit status 1 and reported that the proposition is false.

~~~lean
theorem strongViolatesContraction : rowSum strongRow < (1 : Lean.Rat) := by
  decide
~~~

## Evidence beyond the file

The equality between the side-face model and the gauge-slab transfer, the independent-strip factorization at arbitrary width, and the all-width application of the comparison theorem remain analytic arguments. The comparison theorem is cited in Cycle 36. The 30-case Python sweep and the printed decimals are computational evidence, and the Lean check covers the finite statements listed above. Independent review of the new statements is pending.
