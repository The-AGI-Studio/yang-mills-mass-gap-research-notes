# Cycle 45. Lean checks the slab width comparison

We asked Lean to check why the smaller blocks failed the simplest test in the wider slab models. Lean recovered the four influences in that row, rejected the claim that their sum is below one, and verified the reported weighted sums. The check concerns the finite models and leaves a width-uniform bound and the Yang–Mills mass gap open.

30 November 2026. **Machine-checked statements about finite models.** [Width comparison](cycle-44.md) · [Lean source](slab_width_blocks.lean)

## What Lean checked

For the left block in layer two the file enumerates all 16 local sign states. Its four cube factors depend on the boundary only through four parities. The file generates the conditional weights, calculates the total variation distances, and takes the four maxima using the boundary masks for the blocks that can affect this row. This calculation is the same at widths three and four. The other fixed-block entries are recorded as exact rational tables. Their 128 entries were read back against the exhaustive Python calculation.

| Lean declaration | Exact statement checked | Axiom list |
| --- | --- | --- |
| `fourInfluences` | Recomputes $`13361/41984`$, $`8507/34528`$, $`9261/31744`$ and $`817/3808`$ for the common row. | `[propext]` |
| `sharedRowFails` | Those four entries sum to $`44741062841/41778603776>1`$. | `[propext]` |
| `weightsPositive` | The eight proposed weights are all positive. | `[]` |
| `fixedPlain` | The largest equal-weight row in both exact tables is the common failing value. | `[propext]` |
| `fixedWeighted` | The largest weighted rows of the two tables are $`3437929916611/3843631547392`$ and $`1696099365632545/1879902252186616`$, both strictly below $`91/100`$. | `[propext]` |
| `fullLayerRows` | The reported whole-layer interior rows add up to the stated bounds and strictly increase from width two to three to four, with the last still below one. | `[propext]` |

Lean reports its standard propositional extensionality axiom as `propext`. The file adds no axioms.

## Replay and failing control

Run with Lean 4.8.0 from the repository root.

~~~sh
lean slab_width_blocks.lean
~~~

In a disposable copy, replace only `(1 : Lean.Rat) < 44741062841 / 41778603776` in `sharedRowFails` with `(44741062841 / 41778603776 : Lean.Rat) < 1`. Lean rejects the altered declaration with exit status 1 because the claimed comparison is false.

The correspondence of the parity masks to the gauge law, the full-layer influence maxima and the rest of the two matrices are the written and Python calculation in Cycle 44. The passage from a weighted row bound to decay of the comparison matrix powers uses the cited theorem outside Lean. Independent review of this cycle is pending. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8)
