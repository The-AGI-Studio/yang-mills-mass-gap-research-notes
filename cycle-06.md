# Cycle 6. Which transfer inequality survives phase selection?

30 November 2026. [Cycle 4 trace family](cycle-04.md) · [Cycle 5 ratio conjecture](cycle-05.md) · [Exact check](phase_transfer.py)

**Classification: source analysis, conditional reasoning and computation.** The calculation tests an implication about phase selection in a transfer model.

## The inequality in a reconstructed phase

The committee assessment has two distinct steps. Equation (12) decomposes the mixed continuum correlations into component correlations indexed by characters $`\xi`$ with measure $`\nu`$. Theorem 6.1 reconstructs the component theories. For the stress-tensor trace from Cycle 4, center within each component and write $`v_\xi`$ for the state obtained by smearing that centered trace in positive Euclidean time. Reflection enters the reconstructed inner product. Use this notation for components in which the centered correlation is defined. [Committee assessment, section 6.1 and Theorem 6.1](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=8)

For a physical block $`\tau>0`$ and time $`t\ge0`$, put $`w_\xi=e^{-tH_\xi/2}v_\xi`$ and $`C_\xi(t)=\|w_\xi\|^2`$. Positivity of the reconstructed energy gives the transfer inequality

```math
0\le C_\xi(t+\tau)=\langle w_\xi,e^{-\tau H_\xi}w_\xi\rangle
\le C_\xi(t).
```

This bound holds within each phase because the transfer spectrum lies in $`[0,1]`$. It uses no estimate in the volume index. Cauchy–Schwarz also gives

```math
C_\xi(t+\tau)^2\le C_\xi(t)C_\xi(t+2\tau).
```

For a nonzero probe, the one-block ratio can therefore increase along the times $`t,t+\tau,t+2\tau,\ldots`$. An early strict factor cannot be carried forward just by iterating the two inequalities. The control obtained in this trace is the factor $`1`$. A factor strictly below one as $`t`$ grows would require additional spectral information. The assessment supplies no mass-gap result. [Committee assessment, section 8](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf#page=13)

## Why an averaged estimate alone can miss a phase

As a conditional comparison, suppose the phase-centered signals are measurable and integrable. Their weighted averages can be tested with nonnegative bounded weights $`b(\xi)`$. A sufficient way to pass a fixed-time inequality to the component level would be to establish

```math
\int b(\xi)\,[C_\xi(t+\tau)-qC_\xi(t)]\,d\nu(\xi)\le0
\qquad\text{for every }b\ge0 .
```

Choosing the indicator of the set where the difference is positive then yields the component inequality for almost every phase. Testing only $`b=1`$ at that time permits cancellations between positive and negative differences. This is an abstract localization requirement. We have no derivation of these weighted inequalities from the committee’s construction. An almost-everywhere result alone would also need a selection argument for the particular phase in use. For countably many probe and time tests, a common full-measure set would be available if each test had such a result.

## Exact check and failing control

Use two phases in the transfer model with their own vacua. At spacing $`1/n`$ give the fast phase the single excited mode $`1`$ and the slow phase the single excited mode $`n`$. Both probes are already centered in their own phase and have unit norm. Each phase’s one-unit ratio is constant in time. In the mixed average give the fast phase weight $`15/16`$ and the slow phase $`1/16`$.

At $`n=4`$, an unweighted early test gives ratio $`361665/1048576<1/2`$. The fast phase on its own gives $`81/256`$. Selecting the slow phase gives $`50625/65536>3/4`$, already at the same time. The aggregate test at factor $`3/4`$ passes while the slow-phase-localized test fails. At time $`12`$, the unweighted average also exceeds $`3/4`$ for each of $`n=4,8,16,32`$.

The phase-wise factor $`1`$ survives every check. The strict factors in these finite slow phases approach $`1`$ as $`n`$ grows. At $`n=32`$ the slow ratio exceeds $`31/32`$, and the lower bound $`1-1/n`$ applies at every cutoff. This is why even a strict factor in each finite slow phase supplies no common contraction for the refinement. Run `python -B phase_transfer.py`.
