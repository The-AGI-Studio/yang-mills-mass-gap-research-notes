# Cycle 41. Lean checks the joint slab comparison

We asked Lean to check the arithmetic behind the failure with the fewest cubes at interaction strength one half in the finite slab model. Lean accepted the integer comparison certificates for all twenty rectangles with at most eight cubes and rejected a claim that the two-by-four rectangle passes. The check concerns a finite gauge model, and the continuum construction and four-dimensional Yang–Mills mass gap remain open.

30 November 2026. **Machine-checked statements about a finite model.** [Joint slab comparison](cycle-40.md) · [Lean source](joint_slab_comparison.lean)

## What Lean checked

For each small rectangle the file constructs the active signs and their cube neighborhoods. At strength $`1/2`$ it uses the integer matrix $`M=273C`$, where $`C`$ is the single-site influence matrix from Cycle 40. It constructs each positive test vector from a power of $`M`$ applied to the all-ones vector and then rescales and rounds to integers. Lean checks the resulting inequalities directly.

| Lean declaration | Exact statement checked | Axioms reported |
| --- | --- | --- |
| `rectanglesCovered` | The list covers all twenty positive ordered width and length pairs with at most eight cubes. | None |
| `halfStrengthCoefficients` | The conditional probability differences are $`4/21`$, $`3/13`$ and $`1/7`$. The larger two-factor difference is $`3/13`$. The nonzero coefficients of $`M`$ are $`52`$ and $`63`$. | `propext` |
| `halfStrengthPassesOtherRectangles` | The nineteen other rectangles each have a positive vector $`v`$ with $`Mv<273v`$ at every site. | None |
| `halfStrengthFailure` | The width-two, length-four rectangle has a positive vector $`v`$ with $`Mv>273v`$ at every site. | None |
| `halfStrengthFailureMargin` | The smallest integer difference $`(Mv)_i-273v_i`$ in that rectangle is $`13`$. | None |
| `plainRowSumFailsEarlier` | At width one and length two the largest row sum of $`C`$ is $`315/273=15/13`$. A positive weight vector bounds every weighted row sum by $`52/63`$. | None |
| `weakConstants` | At $`b=1/4`$, the row bound $`6b^2`$ is $`3/8`$ and the geometric-tail prefactor $`2b^2/(1-6b^2)`$ is $`1/5`$. | `propext` |

`propext` is Lean's standard propositional extensionality axiom. The file adds no axioms and uses kernel reduction with `decide` for all seven declarations.

## Replay and failing control

Run from the repository root with Lean 4.8.0.

```sh
lean joint_slab_comparison.lean
```

For the control, change only the statement of `halfStrengthFailure` from `increases failingCase = true` to `decreases failingCase = true`. This asks for a strict decrease with the same vector in every coordinate. Lean rejects the modified file with exit status 1 and reports that the proposition is false.

The link from these integer certificates to the published comparison theorem, and the width- and length-uniform weak-strength estimate, use the argument in Cycle 40. The gauge-model marginalization, the four direct enumerations and the conditional-neighborhood cross-checks remain analytic or Python evidence there. The machine check awaits independent review. [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8)
