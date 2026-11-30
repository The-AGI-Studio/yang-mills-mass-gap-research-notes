# Yang–Mills research by mathematical topic

These notes follow a sequence of finite models from transfer matrices to plaquette and block comparisons in gauge slabs. Start with the section closest to your question. Entries give the result and its scope, and each link retains the original address of the detailed note.

This is research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## Transfer matrices and correlation tests

- [Finite gaps and a gapless transfer limit](../cycle-01.md)\
  Every finite model had a positive gap, while its limit had energies arbitrarily close to zero.\
  A positive finite-volume gap leaves the limiting transfer spectrum open.
- [From lattice separation to physical time](../cycle-02.md)\
  The source bound controls fixed windows. At spacing 1/4, one physical unit takes four lattice steps.\
  Fixed physical windows leave the large-time rate open.
- [An exponential benchmark under refinement](../cycle-03.md)\
  All 75 exact grid comparisons passed. At time 12 the signal exceeded the proposed exponential benchmark by more than 40 times.\
  The 75 checks are on a constructed transfer model and a finite grid.
- [Late-time ratios in a selected phase](../cycle-04.md)\
  Early ratios missed the slow mode, and centering by the mixed mean left a constant residual.\
  The two-mode calculation treats one probe and one choice of centering.
- [A common late-time rate](../cycle-05.md)\
  A factor of 0.75 failed at three spacings. The limiting model probe’s one-unit ratio tends to one.\
  A failing ratio in a toy model leaves the reconstructed gauge theory open.
- [Transfer inequalities after phase selection](../cycle-06.md)\
  Positivity supplied factor one. The slow phase exceeded 0.75 even while the early average passed.\
  The estimate from positivity alone allows contraction factor one.
- [Small slow components in two transfer models](../cycle-07.md)\
  A small slow contribution passed the early tests in a transfer tower and a random walk. Both models breached the threshold late.\
  The examples show a failure of early tests and leave the phase spectrum open.
- [Two probes and their slow difference](../cycle-08.md)\
  Each probe returned about 0.289 on its own. Their difference returned 0.875 and failed the 0.75 threshold.\
  The finite example tests two probes in one span.
- [Exact cross-correlations and approximate agreement](../cycle-09.md)\
  Measurements with an absolute tolerance could still hide the slow mode. The exact matrix test exposed it using one time step.\
  The joint check covers the chosen probe span. Density in a full sector is a separate premise.
- [Lean check of the two-probe ratios](../cycle-11.md)\
  Lean checked the two separate ratios and their failing difference using exact fractions. The file adds no axioms.\
  The declarations concern rational data for a finite model.
- [Covariance errors and physical decay](../cycle-12.md)\
  In the models, an exponentially shrinking error preserves a rate. A uniformly small error can hide a slowly decaying contribution.\
  The computation gives a sufficient error-decay rule in the model. Establishing it after gauge blocking remains open.
- [Local and whole-chain perturbations](../cycle-14.md)\
  The nearest-neighbor change gave exponential decay independent of chain length. A change favoring alignment of the whole chain left an error of at least 3/64.\
  The decay and counterexample concern an open chain.
- [Lean checks of the chain estimates](../cycle-15.md)\
  Lean checked both bounds at every positive separation and rejected reversing the exact comparison at distance eight.\
  Lean checks the exact chain inequalities. The model-to-field-theory passage remains open.
- [Two paths on a periodic chain](../cycle-16.md)\
  The exponential bound survived with twice the open-chain prefactor. Rewarding alignment of the whole ring left a persistent error.\
  The bound is for a ring with the stated weights.
- [Lean checks of the periodic comparison](../cycle-17.md)\
  Lean checked the uniform bounds and rejected requiring whole-ring alignment to satisfy the periodic bound at distance eight.\
  The declarations concern the exact chain covariance formulas.

## One-layer influence in gauge slabs

- [One plaquette and the full section](../cycle-34.md)\
  Coupling changed the local response as width grew. Independent strips kept the same local response while the whole-section influence increased.\
  The coupled and independent-strip computations cover selected widths.
- [Lean checks of the local influence increase](../cycle-35.md)\
  Lean checked the exact local increase, the larger retained fraction and the independent-strip comparison.\
  The finite comparisons leave the trend at general width open.
- [A width-uniform one-layer influence bound](../cycle-36.md)\
  At low strength the one-layer sum is bounded by 20/63 at every width. It reached 1.108057 at width five and strength 31/32.\
  The one-layer argument uses weak strength. Later-layer weights require a different estimate.
- [Lean checks of single-flip influence sums](../cycle-37.md)\
  Lean checked the exact weak row and the strong sum above 11/10, and rejected the claim that the strong sum is below one.\
  Lean checks finite rational rows. The all-width argument uses the cited comparison theorem.
- [Boundary influence in finite Z₂ gauge slabs](../boundary-influence-z2-slabs.md)\
  In this finite model of square-face signs, a standard comparison theorem bounds how quickly the effect of a starting-boundary change falls across layers at weak interaction.\
  The hypotheses fix the model, boundary conditions and weak-strength ranges. The continuum problem remains open.

## Finite gauge slabs and block updates

- [Winding loops and a whole-strip interaction](../cycle-18.md)\
  Changing local plaquette weights gave an area-decaying error. Rewarding flatness of the whole strip left a persistent error.\
  The winding-loop result concerns the two-dimensional cylinder.
- [Lean checks of the winding-loop model](../cycle-19.md)\
  Lean checked the local envelope and the whole-strip floor. It rejected requiring the whole-strip change to meet the local envelope in the three-by-two example.\
  The declarations check the local envelope and the exact control on the stated model.
- [Fixed and size-dependent weights on the torus](../cycle-20.md)\
  The exponential bound survived with a factor of two at fixed strengths. A local interaction that grew with size left a persistent error.\
  The correlation being tested is for winding loops on a finite torus.
- [Lean checks of torus winding-loop estimates](../cycle-21.md)\
  Lean checked the larger fixed-coupling bound and rejected requiring the tuned example to meet it.\
  The exact statements leave the continuum scaling of the gauge model open.
- [Single plaquettes under torus tuning](../cycle-22.md)\
  Tuning left an inverse-square covariance error for single plaquettes. Differences of adjacent plaquettes gave zero covariance at the same separations.\
  The inverse-square term arises from the tuned torus model and chosen observables.
- [Lean checks of the local torus comparisons](../cycle-23.md)\
  Lean checked the factorization, cancellation and exact comparison. It rejected requiring the tuned example to meet the fixed-strength bound.\
  The declarations concern the exact rational comparison and cancellation.
- [Plaquette covariance in a narrow open slab](../cycle-24.md)\
  An exponential bound survived tuning in the narrow three-dimensional slab. The side-face differences had zero covariance.\
  The all-length argument uses the stated narrow cross section.
- [Lean checks of the narrow slab covariance](../cycle-25.md)\
  Lean checked the transfer arithmetic and the three-cube error. It rejected transplanting the torus-style floor.\
  The formal check verifies finite inputs and transfer arithmetic.
- [Interior plaquettes and boundary weights](../cycle-26.md)\
  The decay bound held with an outer cube on each side. Removing both outer cubes broke it in a matched control.\
  Separating the probes from both boundaries is part of the estimate.
- [Lean checks of the interior and boundary examples](../cycle-27.md)\
  Lean checked both exact errors and rejected applying the interior threshold to the boundary example.\
  The checks concern the specified exact comparisons.
- [Interior estimates in a two-cube-wide slab](../cycle-28.md)\
  All 7,776 interior comparisons fit the bound. The matched boundary example exceeded it.\
  The enumeration covers a finite range of lengths, locations and parameters.
- [Lean checks in the two-cube-wide slab](../cycle-29.md)\
  Lean checked the wider slab comparison and rejected extending the interior bound to the boundary example.\
  The checked rational cases leave a general-width estimate open.
- [Three-layer contraction at width two](../cycle-30.md)\
  Three-layer steps gave a uniform factor of 15/16. Removing the cross-section weights left an error of 0.801046 at separation 48.\
  The decay rate applies at fixed width in lattice units.
- [Lean checks of the three-layer comparison](../cycle-31.md)\
  Lean checked 48 matrix entries at three parameter values. It rejected extending the weighted bound to the control.\
  The 48 checked entries cover three parameter values.
- [Three-layer contraction at width three](../cycle-32.md)\
  The same argument gives a factor of 63/64 per three layers. Reusing the width-two constant fails, and removing the weights leaves a persistent error.\
  The rate is for width three. A width-uniform rate remains open.
- [Lean checks of the width-three comparison](../cycle-33.md)\
  Lean checked 192 entries at three parameter values, the failed width-two constant and the failing control without cross-section weights.\
  The 192 checks concern three parameter values.
- [Conditional weights from later layers](../cycle-38.md)\
  All tested weak rows stayed below 20/63. Removing future weights changed the exact two-layer marginal and erased distant effects.\
  The example tests the shortcut that discards future factors. Joint control requires new sums.
- [Single-site comparison with all layers retained](../cycle-40.md)\
  The joint law gives width- and length-uniform decay at weak strength. At strength 1/2 the comparison condition first fails at width two and length four.\
  The spatially uniform bound is at weak strength for the stated finite slabs.
- [Lean checks of the joint slab comparison](../cycle-41.md)\
  Lean checked positive-vector certificates for all twenty rectangles through eight cubes and rejected contraction for the two-by-four control.\
  The checks cover twenty finite rectangles and one failing control.
- [Whole-layer updates in the two-by-four slab](../cycle-42.md)\
  The two-by-four slab contracts under five-sign layer updates with row sum about 0.586. Single-plaquette updates still fail on the same law.\
  The contraction is for one finite rectangle and one interaction strength.
- [Lean checks of the two-by-four block comparison](../cycle-43.md)\
  Lean checked the exact row bound and zero-strength control. It rejected the assertion that the row bound reaches one.\
  The finite computation covers the reported block law and its controls.
- [Whole-layer and two-column updates at widths three and four](../cycle-44.md)\
  Whole-layer row bounds rise to 0.796 at width four. Two-column blocks exceed one with equal weights and stay below 0.91 with the tested weights.\
  The weighted inequalities cover the two reported widths.
- [Lean checks of the block width comparisons](../cycle-45.md)\
  Lean recomputed the shared failing row and checked the two weighted tables, both below 0.91. Reversing the failing-row inequality was rejected.\
  The exact matrices cover widths three and four at the tested strength.
- [Two-column blocks at widths five and six](../cycle-47.md)\
  Every positive weighting of the tested common comparison matrix exceeds one at both widths. Changing the partition or comparison remains open.\
  The obstruction concerns this common comparison matrix and partition. Other estimates remain possible.

- [Three-column block influence](three-column-block-comparison.md)\
  One positive vector gives strict contraction at widths five and six. Equal weights fail.\
  The two computations fix the slab length at four and the strength at one half.

- [Three-column blocks at widths seven and eight](three-column-blocks-at-larger-widths.md)\
  A single expansion vector rules out strict contraction at both widths.\
  The obstruction fixes the three-column partition, four layers and the weight parameter.

- [Influence of individual starting sections](fixed-start-block-influence.md)\
  Fixing the initial signs changes the matrices. All 32 still fail the comparison condition.\
  The certificate concerns the actual two-column block conditionals of the five-by-four slab.

- [Direct boundary influence across four slab layers](direct-boundary-influence.md)\
  Computes the actual influence for every section, target column and measured layer in widths one to five.\
  The calculation fixes four layers and the weight parameter; a general decay estimate remains open.

- [Lean check of direct boundary influence](formal-check-of-direct-boundary-influence.md)\
  Computes the transfer weights independently in Lean and matches the exact finite table.\
  The check uses the Lean compiled evaluator and the stated four-layer models.

- [A hand certificate for one fixed starting section](fixed-start-hand-certificate.md)\
  Reconstructs 46 conditional-law witnesses and the 12 weighted rows for the all-positive start.\
  Other starts are covered by the separate exact enumeration.

- [Boundary influence at every length in the width-five slab](width-five-transfer-decay-at-every-length.md)\
  A finite transfer certificate gives an exponential depth bound at every length and with any positive final weight.\
  An independent AI reviewer passed the width-five argument at [revision 5055d6c](https://github.com/The-AGI-Studio/yang-mills-mass-gap-research-notes/blob/5055d6c65504e7a800c9b72152e0244b2e472ca1/notes/width-five-transfer-decay-at-every-length.md). No human mathematician has reviewed it. Width-independent and continuum estimates remain open.

- [Why a failed comparison test can coexist with decay](why-a-sufficient-comparison-can-fail.md)\
  Gives three exact values showing that the stated sufficient matrix test fails while the chosen direct influence decays.\
  The three values concern the same four-layer model. The all-length estimate is given separately.

- [Boundary decay at widths six and seven](boundary-decay-at-widths-six-and-seven.md)\
  Larger groups retain the width-five exponential base at widths six and seven. Direct influence stays small in the tested slabs.\
  The prefactor still depends on width, and the every-length derivation awaits independent review.

- [A conjecture for boundary decay uniform in width](conjecture-for-width-uniform-boundary-decay.md)\
  One conjectural inequality with a width-independent prefactor, with a local coupling criterion that would suffice.\
  The conjecture concerns a fixed binary gauge slab in lattice units. The continuum construction and its spectrum remain separate.

- [Starting-column influence at width eight](starting-column-influence-at-width-eight.md)\
  An exact width-eight grid separates the measured effect into each starting-column contribution.\
  The absolute profile passes on the finite grid. Decay relative to the central contribution fails as the influence spreads sideways.

- [A summable sideways bound for one free-end layer](summable-sideways-bound-for-one-layer.md)\
  Derives a width-independent sideways estimate when the target is one layer from the start and there are no later layers.\
  A width-two control exhibits the precise conditional independence that fails when a second layer is retained.

## Continuum scaling and open questions

- [Strong-coupling estimates and the Wilson tuning](../cycle-10.md)\
  For four-dimensional SU(2), the strong-coupling estimate needs the assessed inverse coupling below 1/12. The continuum tuning eventually exceeds it.\
  The calculation is a threshold comparison in one gauge-group convention.
- [Lean checks of the coupling-unit conversion](../cycle-13.md)\
  Lean checked the factor of four, the strict boundary and the sign flip.\
  The declarations concern exact conversion and the strict threshold.
- [What remains between the models and Yang–Mills](../cycle-39.md)\
  One table traces all 38 prior cycles to their first barriers. The map ranks three obstacles that finite calculations cannot resolve on their own.\
  The obstacle map records dependencies and open questions.
- [Survey of the Yang–Mills problem](../research-map.md)\
  States the problem and surveys constructive results, lattice estimates and recent claims.\
  The literature survey identifies open mathematical and verification questions.

## Project guide and references

- [Repository introduction](../README.md)\
  Sets out the problem, disclosures and reading routes.\
  The public introduction states the status of this research.
- [Research in brief](../summary.md)\
  Gives the short chronological account of the research.\
  The timeline is a guide to the detailed notes and computations.
- [Source ledger](../sources.md)\
  Records checked links and what they support.\
  Each entry has the scope and evidence type stated there.
- [Licences for the notes and code](../LICENSE.md)\
  Sets out separate terms for prose and for code.\
  Consult the applicable terms before reuse.

- [Formal checks](../formal-proofs/README.md)\
  Lists the Lean declarations by model, with links to their scope and controls.\
  The declarations check the cases stated in their accompanying notes.
- [Citation metadata](../CITATION.cff)\
  Gives the repository title, author and address for citations.\
  For a mathematical claim, also identify the note and exact revision.
