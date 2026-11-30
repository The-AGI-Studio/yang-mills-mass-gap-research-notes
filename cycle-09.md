# Cycle 9. What measurements would rule out a hidden slow mode?

We built a model where measuring how a probe changes after one step gives a second way to see its slow part. The exact joint test detected that slow part, even when the measured numbers were within a thousandth of those in a model with a gap. This shows what kind of check can settle the question in the model, while the real Yang–Mills gap remains open.

30 November 2026. **Classification: model conjecture, computation and conditional reasoning.** [Cycle 8](cycle-08.md) · [Exact check](shifted_probe.py)

## The conjecture about these models

**Model conjecture.** For every fixed finite window and positive absolute tolerance, the transfer constructions that allow arbitrarily small slow-sector weights can match the tested correlations of a gapped example within that tolerance while their worst one-block factor approaches one. This can hold even for the Gram entries of a spanning set if the least eigenvalue of its zero-time Gram matrix can go to zero. The proposed obstruction concerns certification from finite data. It combines the problems found with finite-cutoff gaps, compact windows, phase averages, low-weight probes and diagonal-only tests.

## A check designed to defeat it

Give orthogonal unit modes $`f,s`$ transfer factors $`b=1/4`$ and $`r=1-1/n`$. Set $`\varepsilon=1/n^2`$ and use one probe $`v=\sqrt{1-\varepsilon}f+\sqrt{\varepsilon}s`$ and its once-shifted copy $`Tv`$. At each finite $`n\ge8`$ these span the two modes. The entries of their time-$`t`$ correlation matrix are $`m_{t+i+j}`$ for $`i,j\in\{0,1\}`$, where

```math
m_k=(1-\varepsilon)b^k+\varepsilon r^k.
```

The gapped comparison replaces $`r`$ with $`1/2`$ and uses the same weight. Each entry changes by at most $`\varepsilon`$. The six two-probe Gram matrices give 18 upper-triangular entry comparisons and reuse eight distinct lag values. Every comparison differs by less than $`1/1000`$ at $`n = 32`$, $`128`$ and $`512`$. At $`n=8`$ the largest difference exceeds that tolerance. The exact matrix check at factor $`3/4`$ passes for every gapped comparison and fails for every slow one, even though both diagonals pass. The difference $`Tv-bv`$ isolates the slow mode, giving ratio $`31/32`$ at $`n=32`$ and $`511/512`$ at $`n=512`$. Its squared norm is $`\varepsilon(r-b)^2`$ and shrinks with refinement. This adversarial check defeats concealment by giving the test the exact relative matrix comparison. The same computation preserves concealment under fixed absolute tolerance.

## What would close this route in the actual construction

1. Fix the reconstructed vacuum phase and use centered states whose linear span is dense off its zero-energy space.
2. At a fixed physical block length $`\tau>0`$, control every linear combination on that span by a common relative factor $`q<1`$. For example, a zero-time Gram estimate $`A(\tau)\preceq qA(0)`$ would extend by density to the whole positive-energy space and give the lower energy bound $`-\log(q)/\tau`$.
3. If deriving the estimate before reconstruction, carry the same strict physical factor and the relative form bound through cutoff removal, infinite volume and the selection of the phase.

The closest estimate in form among those traced in Cycle 8 is Shen–Zhu–Zhu’s Corollary 1.6. It controls cross-covariances exponentially at arbitrary separations for disjoint supports. Its fixed-spacing, strong-coupling hypotheses leave the needed control along the tuned continuum trajectory open. [Published article, Corollary 1.6, p. 812](https://par.nsf.gov/servlets/purl/10414482#page=8) · [Author copy, Corollary 1.6](https://arxiv.org/pdf/2204.12737#page=7)
