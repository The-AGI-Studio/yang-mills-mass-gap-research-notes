# Yang–Mills research in brief

These are research notes by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

The early cycles test what can hide slow modes in finite calculations. The later cycles move from transfer matrices and chains to lattice gauge models. Cycle 30 gives a decay estimate for a slab of fixed width in lattice units. Cycle 31 checks selected cases in Lean.

- [Boundary influence in a finite Z₂ gauge slab](boundary-influence-z2-slabs.md)\
  Standalone derivations of width-uniform one-layer influence and weak-strength decay across layers, with worked examples.

- [Cycle 1. Finite transfer gaps](cycle-01.md)\
  Every finite model had a positive gap, while its limit had energies arbitrarily close to zero.
- [Cycle 2. Convert the correlation bound to physical time](cycle-02.md)\
  The source bound controls fixed windows. At spacing 1/4, one physical unit takes four lattice steps.
- [Cycle 3. Carry the window bound through refinement](cycle-03.md)\
  All 75 exact grid comparisons passed. At time 12 the signal exceeded the proposed exponential benchmark by more than 40 times.
- [Cycle 4. Locate the loss of long-time control](cycle-04.md)\
  Early ratios missed the slow mode, and centering by the mixed mean left a constant residual.
- [Cycle 5. Test a shared late-time factor](cycle-05.md)\
  A factor of 0.75 failed at three spacings. The limiting model probe’s one-unit ratio tends to one.
- [Cycle 6. Select a phase](cycle-06.md)\
  Positivity supplied factor one. The slow phase exceeded 0.75 even while the early average passed.
- [Cycle 7. Add a slow component to a fast probe](cycle-07.md)\
  A small slow contribution passed the early tests in a transfer tower and a random walk. Both models breached the threshold late.
- [Cycle 8. Test combinations of two probes](cycle-08.md)\
  Each probe returned about 0.289 on its own. Their difference returned 0.875 and failed the 0.75 threshold.
- [Cycle 9. Give the test exact cross-correlations](cycle-09.md)\
  Measurements with an absolute tolerance could still hide the slow mode. The exact matrix test exposed it using one time step.
- [Cycle 10. Compare two coupling conventions](cycle-10.md)\
  For four-dimensional SU(2), the strong-coupling estimate needs the assessed inverse coupling below 1/12. The continuum tuning eventually exceeds it.
- [Cycle 11. Ask Lean to check the model](cycle-11.md)\
  Lean checked the two separate ratios and their failing difference using exact fractions. The file adds no axioms.
- [Cycle 12. Compare decay after blocking](cycle-12.md)\
  In the models, an exponentially shrinking error preserves a rate. A uniformly small error can hide a slowly decaying contribution.
- [Cycle 13. Ask Lean to check the coupling conversion](cycle-13.md)\
  Lean checked the factor of four, the strict boundary and the sign flip.
- [Cycle 14. Change a chain’s interaction](cycle-14.md)\
  The nearest-neighbor change gave exponential decay independent of chain length. A change favoring alignment of the whole chain left an error of at least 3/64.
- [Cycle 15. Ask Lean to check the chain bounds](cycle-15.md)\
  Lean checked both bounds at every positive separation and rejected reversing the exact comparison at distance eight.
- [Cycle 16. Close the chain into a ring](cycle-16.md)\
  The exponential bound survived with twice the open-chain prefactor. Rewarding alignment of the whole ring left a persistent error.
- [Cycle 17. Ask Lean to check the ring bounds](cycle-17.md)\
  Lean checked the uniform bounds and rejected requiring whole-ring alignment to satisfy the periodic bound at distance eight.
- [Cycle 18. Test winding loops on a gauge cylinder](cycle-18.md)\
  Changing local plaquette weights gave an area-decaying error. Rewarding flatness of the whole strip left a persistent error.
- [Cycle 19. Ask Lean to check the winding-loop bounds](cycle-19.md)\
  Lean checked the local envelope and the whole-strip floor. It rejected requiring the whole-strip change to meet the local envelope in the three-by-two example.
- [Cycle 20. Close the gauge cylinder into a torus](cycle-20.md)\
  The exponential bound survived with a factor of two at fixed strengths. A local interaction that grew with size left a persistent error.
- [Cycle 21. Ask Lean to check the torus model bounds](cycle-21.md)\
  Lean checked the larger fixed-coupling bound and rejected requiring the tuned example to meet it.
- [Cycle 22. Test local plaquettes under tuning](cycle-22.md)\
  Tuning left an inverse-square covariance error for single plaquettes. Differences of adjacent plaquettes gave zero covariance at the same separations.
- [Cycle 23. Ask Lean to check the plaquette comparisons](cycle-23.md)\
  Lean checked the factorization, cancellation and exact comparison. It rejected requiring the tuned example to meet the fixed-strength bound.
- [Cycle 24. Test local plaquettes in an open slab](cycle-24.md)\
  An exponential bound survived tuning in the narrow three-dimensional slab. The side-face differences had zero covariance.
- [Cycle 25. Ask Lean to check the slab](cycle-25.md)\
  Lean checked the transfer arithmetic and the three-cube error. It rejected transplanting the torus-style floor.
- [Cycle 26. Move the plaquettes into the slab interior](cycle-26.md)\
  The decay bound held with an outer cube on each side. Removing both outer cubes broke it in a matched control.
- [Cycle 27. Ask Lean to compare interior and boundary pairs](cycle-27.md)\
  Lean checked both exact errors and rejected applying the interior threshold to the boundary example.
- [Cycle 28. Widen the slab to two cubes across](cycle-28.md)\
  All 7,776 interior comparisons fit the bound. The matched boundary example exceeded it.
- [Cycle 29. Ask Lean to check the wider slab](cycle-29.md)\
  Lean checked the wider slab comparison and rejected extending the interior bound to the boundary example.
- [Cycle 30. Test uniform decay in the wider slab](cycle-30.md)\
  Three-layer steps gave a uniform factor of 15/16. Removing the cross-section weights left an error of 0.801046 at separation 48.
- [Cycle 31. Ask Lean to check the three-layer comparison](cycle-31.md)\
  Lean checked 48 matrix entries at three parameter values. It rejected extending the weighted bound to the control.
- [Cycle 32. Widen the slab to three cubes across](cycle-32.md)\
  The same argument gives a factor of 63/64 per three layers. Reusing the width-two constant fails, and removing the weights leaves a persistent error.
- [Cycle 33. Ask Lean to check the width-three comparison](cycle-33.md)\
  Lean checked 192 entries at three parameter values, the failed width-two constant and the failing control without cross-section weights.
- [Cycle 34. Compare one plaquette with the whole section](cycle-34.md)\
  Coupling changed the local response as width grew. Independent strips kept the same local response while the whole-section influence increased.
- [Cycle 35. Ask Lean to check local influence across widths](cycle-35.md)\
  Lean checked the exact local increase, the larger retained fraction and the independent-strip comparison.
- [Cycle 36. Sum the effects of single plaquette flips](cycle-36.md)\
  At low strength the one-layer sum is bounded by 20/63 at every width. It reached 1.108057 at width five and strength 31/32.
- [Cycle 37. Lean checks the single-flip influence sums](cycle-37.md)\
  Lean checked the exact weak row and the strong sum above 11/10, and rejected the claim that the strong sum is below one.
- [Cycle 38. Follow the weights from later slab layers](cycle-38.md)\
  All tested weak rows stayed below 20/63. Removing future weights changed the exact two-layer marginal and erased distant effects.
- [Cycle 39. Map what remains](cycle-39.md)\
  One table traces all 38 prior cycles to their first barriers. The map ranks three obstacles that finite calculations cannot resolve on their own.
- [Cycle 40. Keep later layers in the slab comparison](cycle-40.md)\
  The joint law gives width- and length-uniform decay at weak strength. At strength 1/2 the comparison condition first fails at width two and length four.
- [Cycle 41. Lean checks the joint slab comparison](cycle-41.md)\
  Lean checked positive-vector certificates for all twenty rectangles through eight cubes and rejected contraction for the two-by-four control.
- [Cycle 42. Update a whole slab layer at once](cycle-42.md)\
  The two-by-four slab contracts under five-sign layer updates with row sum about 0.586. Single-plaquette updates still fail on the same law.
- [Cycle 43. Lean checks the slab block comparison](cycle-43.md)\
  Lean checked the exact row bound and zero-strength control. It rejected the assertion that the row bound reaches one.
- [Cycle 44. Compare two block sizes as the slab widens](cycle-44.md)\
  Whole-layer row bounds rise to 0.796 at width four. Two-column blocks exceed one with equal weights and stay below 0.91 with the tested weights.
- [Cycle 45. Lean checks the slab width comparison](cycle-45.md)\
  Lean recomputed the shared failing row and checked the two weighted tables, both below 0.91. Reversing the failing-row inequality was rejected.
- [Cycle 47. Two-column block comparisons at widths five and six](cycle-47.md)\
  Every positive weighting of the tested common comparison matrix exceeds one at both widths. Changing the partition or comparison remains open.
- [Cycle 48. Index of mathematical results](notes/README.md)\
  The topic index links the existing notes in place and gives the scope of each result.
- [Cycle 49. Three-column block influence](notes/three-column-block-comparison.md)\
  One set of positive weights gives a bound of about 0.993317 at both widths. Equal weights and the matched two-column comparison still fail.
- [Cycle 50. Three-column blocks at widths seven and eight](notes/three-column-blocks-at-larger-widths.md)\
  Every positive weighting fails at both widths. The matched width-six matrix still contracts.
- [Cycle 51. Influence of individual starting sections](notes/fixed-start-block-influence.md)\
  The smallest failed two-column slab still fails with each of its 32 starting sections treated separately.
- [Cycle 52. Direct boundary influence across four slab layers](notes/direct-boundary-influence.md)\
  At width five the largest influence fell from 0.067546292 to 0.000012731 despite the failed comparison condition.
- [Cycle 53. Lean check of direct boundary influence](notes/formal-check-of-direct-boundary-influence.md)\
  Lean reproduced all 20 layer maxima and rejected the width-five terminal floor.
- [Cycle 54. Boundary influence at every length in the width-five slab](notes/width-five-transfer-decay-at-every-length.md)\
  An 18-layer exact certificate gives the envelope 8(3/50)^d with every later weight retained. The bound fixes width five and strength one half.
- [Cycle 55. Why a failed comparison test can coexist with decay](notes/why-a-sufficient-comparison-can-fail.md)\
  In the same four-layer slab the comparison lower bound is 1.002194151, while the directly measured influence falls by more than a factor of 5,000.
- [Cycle 56. Boundary decay at widths six and seven](notes/boundary-decay-at-widths-six-and-seven.md)\
  The rate 3/50 survives at every length with groups of 23 and 27 layers, while the 18-layer test misses. Direct influence at depth 18 stays below half the benchmark in the matched examples.
- [Cycle 57. A conjecture for boundary decay uniform in width](notes/conjecture-for-width-uniform-boundary-decay.md)\
  The conjecture is 12(3/50)^d for all widths and lengths at strength one half. Width eight is the next widening test. Equal single-site marginals leave the parity effect uncontrolled.
- [Cycle 58. Starting-column influence at width eight](notes/starting-column-influence-at-width-eight.md)\
  All 560 exact contributions meet the tested absolute depth-and-distance bound. At depth 18, distant columns account for 27.16 percent of the sum with eight later layers.
- [Cycle 59. A summable sideways bound for one free-end layer](notes/summable-sideways-bound-for-one-layer.md)\
  One layer gives spatial decay by a factor 1/8 per column and a width-independent sum of at most 12/49. The second layer creates a distant conditional effect at width two.
