# Why a failed comparison test can coexist with decay

We compared a sufficient matrix test with the quantity it was intended to help bound in one finite gauge slab. The matrix test fails, while the directly measured boundary influence falls by more than a factor of 5,000 between the first and fourth layers. This result concerns one finite model and does not establish long-distance decay or a mass gap in Yang–Mills theory.

30 November 2026. **Exact finite-model computation.** [The fixed-start comparison](fixed-start-block-influence.md) · [The direct influence calculation](direct-boundary-influence.md) · [Recompute the three numbers](../computations/comparison_failure_and_decay.py)

## The matched finite model

Both calculations use the same width-five slab, four layers, strength $`b=1/2`$, a fixed starting section and a free end. The comparison calculation divides every layer into blocks of two, two and one columns. The direct calculation asks how flipping one starting sign changes the probability that a specified later plaquette sign is positive.

These are different questions about the same finite law. The matrix criterion is a sufficient route to a bound. Failing that route does not logically say that every observable must retain a large boundary effect.

## Three numbers

**Computed number 1.** For every one of the 32 starting sections, the fixed-start influence matrix $`C_s`$ and the positive vector
```math
v=(10,9,3,15,17,8,13,19,11,6,11,8)
```
satisfy
```math
C_s v\geq r v,\qquad r=\frac{24595916}{24542067}=1.002194\ldots>1.
```
The strict inequality can be checked by subtraction, since $`24595916-24542067=53849`$. Thus this weighted matrix comparison does not contract.

**Computed numbers 2 and 3.** For the direct single-plaquette observable, the largest summed influence is
```math
A_1=
\frac{1874856074004653247007766214517295456562238397136486408998799728}
{27756609845816886442732306913099485895614430907095552043408110379}
=0.067546292015\ldots
```
at the first layer and
```math
A_4=
\frac{257937752959277895834582916666414119571032708253640738829474}
{20261199362154678720196427763054701624362350506710001510531059877}
=0.000012730626\ldots
```
at the fourth layer. Cross-multiplication gives $`A_1>1/15`$ and $`A_4<1/75000`$. Consequently
```math
\frac{A_4}{A_1}<\frac{1/75000}{1/15}=\frac1{5000}.
```

The first statement is a certificate that the chosen sufficient comparison fails. The other two statements measure a particular boundary response directly. Together they show why failure of the sufficient criterion is not evidence that this response fails to decay.

## What is hand-checkable and what was enumerated

The [hand certificate](fixed-start-hand-certificate.md#the-12-weighted-inequalities) gives row nine as $`24595916/2231097`$ before dividing by $`v_9=11`$, and gives all the other row quotients for the all-positive starting section. The [fixed-start calculation](fixed-start-block-influence.md) checks the remaining 31 sections. To recompute the direct values, use the [32-state transfer and normalization](direct-boundary-influence.md#what-is-measured). For $`d=1`$ and $`d=4`$, form $`T^dP_iT^{4-d}\mathbf{1}`$ and divide its entries by those of $`T^4\mathbf{1}`$. For each starting bit take the largest change in that ratio, then sum over the five bits and take the maximum over the five target columns. The accompanying program carries out this finite enumeration with exact arithmetic.

The planted control asks the fourth-layer value to be at least $`A_1/5000`$. It exits with status 1 because the exact inequality is reversed.

~~~sh
python -B computations/comparison_failure_and_decay.py
python -B computations/comparison_failure_and_decay.py --require-terminal-floor
~~~

## What remains open

The three numbers alone concern four layers. The [separate transfer estimate](width-five-transfer-decay-at-every-length.md) controls every length at the same width. An estimate uniform in slab width, a four-dimensional non-Abelian construction and a continuum physical mass scale remain open.
