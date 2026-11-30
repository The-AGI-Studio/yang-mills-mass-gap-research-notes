# Lean check of direct boundary influence in finite slabs

We asked Lean to calculate the same boundary effects from the square signs and their weights. It reproduced all 20 layer maxima in the finite models, checked the zero-interaction control, and rejected the proposed lower bound on the final-layer effect. The check covers the stated four-layer slabs and leaves a general decay theorem and the Yang–Mills problem open.

30 November 2026. **Machine-checked finite computation.** [Direct calculation](direct-boundary-influence.md) · [Lean source](../formal-proofs/direct_boundary_influence.lean)

## What the checker computes

The Lean file constructs the one-layer integer transfer weights at $`b=1/2`$ by summing over the side signs. The individual face weights, up to an overall factor, are 3 and 1. Each cube factor after the private signs are summed has weights 5 and 3 for even and odd parity respectively. This gives the same normalized law as the transfer weights used in the Python calculation. For each width and depth, Lean propagates the indicator-weighted future sum and divides by the total free-end weight. It forms the change for every single starting-sign flip with exact rational arithmetic.

| Lean declaration | Checked statement |
| --- | --- |
| reportedMaxima | The 20 exact layer maxima at widths one to five are the fractions reported by the Python calculation. |
| sixPercentBound | Each of the 15 tested next-layer maxima is positive and below $`3/50`$ times its preceding maximum. |
| zeroParameter | All 60 target effects are zero when the transfer weights are uniform at $`b=0`$. |
| terminalBelowFloor | The final-layer maximum at width five is below $`1/1000`$. |
| rejectsTerminalFloor | The claimed lower bound of $`1/1000`$ on that same maximum is false. |

With Lean 4.8.0, run from the repository root:

~~~sh
lean formal-proofs/direct_boundary_influence.lean
~~~

The file prints the axiom list for each declaration. In this version all five lists are exactly [propext, Lean.ofReduceBool]. The native decision tactic uses Lean's compiled evaluator, so the result depends on that evaluator. As a separate control, trying to establish the positive assertion that the final-layer maximum is at least $`1/1000`$ in a scratch copy makes Lean exit with status 1. The versioned file checks its negation. [Lean 4.8.0 axiom definition](https://github.com/leanprover/lean4/blob/v4.8.0/src/Init/Core.lean)

## Scope

The checker starts from the explicit integer slab weights. The derivation relating those weights to the gauge slab is in the [model definition](../boundary-influence-z2-slabs.md#model-and-comparison-theorem). The conditional comparison theorem used in the earlier notes remains a cited theorem. The Python table's decimal rounding and identification of the maximizing columns remain separate numerical checks. The exact Lean statements concern only the specified widths, four layers, and weight parameters zero and one half.
