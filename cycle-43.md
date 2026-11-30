# Cycle 43. Lean checks the slab block comparison

We asked Lean to check the exact numbers behind the slab model's block comparison. Lean recovered the same influence sum, about 0.586, and rejected a version that says it is at least one. The check concerns the finite slab model, and it leaves the continuum construction and the Yang–Mills mass gap open.

30 November 2026. **Machine-checked statements about a finite model.** [The block calculation](cycle-42.md) · [Lean source](slab_layer_blocks.lean)

## What Lean checked

The file generates the 32 states of a five-sign block. It uses the incoming cube factors and, when a right neighbor is present, the outgoing factors from the next layer. It computes total variation with integer weight products before dividing by the product of the normalizing totals. It enumerates the boundary-pattern comparisons and checks the maxima and row inequalities over the rationals.

| Lean declaration | Exact statement checked | Axioms reported |
| --- | --- | --- |
| `comparisonCounts` | Six unordered pairs of boundary patterns give 24 comparisons in each direction for blocks with two neighbors and six at the free end. | `propext` |
| `leftMaximum` | The largest left influence with a right neighbor is $`6214/20881`$. | `propext` |
| `rightMaximum` | The largest right influence is $`3057/10598`$. | `propext` |
| `endMaximum` | The largest left influence at the free end is $`892/3133`$. | `propext` |
| `rowContraction` | The interior sum is $`18527027/31613834`$. Both exterior row bounds are at most this value, which is strictly below one. | `propext` |
| `zeroControl` | At zero strength every tested influence is zero. | `propext` |

The exact axiom list for each declaration is `[propext]`, Lean's standard propositional extensionality axiom. The file adds no axioms.

## Replay and failing control

Run from the repository root with Lean 4.8.0.

~~~sh
lean slab_layer_blocks.lean
~~~

For the false variant, change only the final inequality in `rowContraction` from `(18527027 / 31613834 : Lean.Rat) < 1` to `(1 : Lean.Rat) ≤ 18527027 / 31613834`. Lean rejects the changed declaration with exit status 1 and identifies the proposition as false.

The match between these conditional weights and the full joint slab law remains the calculation and argument in Cycle 42. That cycle also contains the 52 representative full-weight cross-checks and the singleton failing control. The step from a row sum below one to the comparison theorem's convergence condition uses the cited theorem outside Lean. Independent review of this cycle is pending. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8)
