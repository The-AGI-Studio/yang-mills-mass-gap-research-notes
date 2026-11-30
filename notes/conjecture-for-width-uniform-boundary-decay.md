# A conjecture for boundary decay uniform in width

We asked what would let one decay estimate apply no matter how wide the gauge slab becomes. The wider-slab calculations support this possibility, so we state a conjecture and give a test that would distinguish it from a bound that grows with the size of a layer. The conjecture concerns the response of one square in this lattice model and leaves the continuum Yang–Mills problem open.

30 November 2026. **Conjecture with finite evidence.** [Width-six and width-seven calculations](boundary-decay-at-widths-six-and-seven.md) · [Recompute the evidence and the control](../computations/width_uniform_boundary_control.py)

## What the conjecture says

**Conjecture 1.** Fix weight parameter $`b=1/2`$ in the thin $`\mathbb{Z}_2`$ cube slab, with free sides, fixed starting signs and a free end. For width $`w`$, length $`L`$, depth $`1\leq d\leq L`$ and target column $`i`$, let $`m_{w,L,d,i}(s)`$ be the probability of a positive target sign when the starting section is $`s`$. Write $`s^{(j)}`$ for $`s`$ with its $`j`$th sign flipped. The claim is that the same constants work for every such slab:

```math
\alpha_i(w,L,d)=\sum_{j=1}^w\max_s
  |m_{w,L,d,i}(s)-m_{w,L,d,i}(s^{(j)})|
\leq 12\left(\frac3{50}\right)^d.
```

Here the maximum is taken separately for each flip before summing. A weaker conjecture would allow any finite constant and any base strictly below one, both independent of $`w,L,d,i`$. An exact violation of the displayed constants would leave the weaker conjecture open.

## Evidence and the first widening test

**Computation 2.** The [width-five calculation](width-five-transfer-decay-at-every-length.md) and [wider certificates](boundary-decay-at-widths-six-and-seven.md) give the same exponential base for every length at widths five, six and seven. Their prefactors are respectively 8, 9.6 and 11.2. The every-length arguments await independent review. In the 28 four-layer cases at widths one through seven and depths one through four, the largest directly computed value divided by $`(3/50)^d`$ is about 1.132723, at width seven and depth one. At depth 18 and widths six and seven, each of the direct values in the length-18 and length-24 controls is below half of $`(3/50)^{18}`$.

The first wider case is width eight. Even if another whole-section group passes there, the available rule of multiplying each single-flip bound by the width gives a prefactor of $`64/5=12.8`$. This would leave Conjecture 1 undecided. For a direct test, start with the central target at width eight, retain the exact remaining-layer weights, and vary the number of later layers as well as depth. Any one value above the stated envelope refutes the conjecture. A failed sufficient comparison, as in [the four-layer example](why-a-sufficient-comparison-can-fail.md), only rules out that certificate.

## A local condition that would suffice

Write $`P_{w,h}^{(r)}=K_{T_w^r,T_w^h\mathbf{1}}`$ for the [normalized transfer](width-five-transfer-decay-at-every-length.md) over $`r`$ layers with $`h`$ later layers. For a function $`f`$ of a section let $`\delta_j f`$ be its largest absolute change under a flip of bit $`j`$, and put $`V(f)=\sum_j\delta_j f`$. The observable at the target is a sign indicator with $`V(f)=1`$.

For a fixed one-bit starting flip $`j`$, choose a joint coupling of the complete output sections from the two starts under $`P_{w,h}^{(r)}`$. Suppose there are upper bounds $`D^{(r)}_{jk}(w,h)`$ for the probability of disagreement at output bit $`k`$, uniform in the choice of the starting pair. A telescoping sum along a path of bit flips, followed by expectation under the coupling, gives

```math
\delta_j(P_{w,h}^{(r)}f)\leq\sum_k D^{(r)}_{jk}(w,h)\,\delta_k f,
\qquad
V(P_{w,h}^{(r)}f)\leq
  \left(\max_k\sum_j D^{(r)}_{jk}(w,h)\right)V(f).
```

**Sufficient condition 3.** One way to get the conjecture would be to construct such couplings with the maximum column sum at most $`q^{32}`$ for $`r=32`$, and at most $`12 q^r`$ for $`1\leq r<32`$, where $`q=3/50`$ and the estimates hold for all $`w,h`$. Split the transfer into a residual followed by 32-layer groups. The normalized composition identity keeps the later weights in every group, so the factors multiply. The residual supplies the factor 12 when present. Without the residual only the group factors are needed.

To keep the sum in a column bounded as width grows, the effect of starting flips far from that target would have to be summable uniformly, including with the actual later-layer weights. A fixed-width or fixed-horizon estimate does not give that summability. An excessive column sum defeats this proposed route without by itself deciding the conjecture.

**Control 4.** Matching output marginals one site at a time cannot replace the joint coupling. On two bits, give the even states probability $`3/8`$ each and the odd states probability $`1/8`$ each, then swap the weights. All single-site marginals are still $`1/2`$. The probability of even parity changes from $`3/4`$ to $`1/4`$. Any joint coupling must therefore disagree somewhere with probability at least $`1/2`$. The script also constructs a coupling attaining $`1/2`$ and rejects treating the two laws as equivalent on the strength of their marginals.

~~~sh
python -B computations/width_uniform_boundary_control.py
python -B computations/width_uniform_boundary_control.py --require-marginals-to-suffice
~~~

## Distance from the Millennium problem

An affirmative answer would give one boundary influence estimate for a fixed abelian group and one class of local observables at a fixed lattice parameter in a three-dimensional slab one cube thick. Widening that slab leaves the group, its one-cube thickness, the lattice spacing and the observable fixed.

The Millennium problem asks for a nontrivial continuum quantum Yang–Mills theory on $`\mathbb{R}^4`$ for every compact simple gauge group, with the stated axiomatic properties and positive vacuum spectral gap. A lattice route must construct continuum correlations along the physical tuning, obtain the required infinite-volume and vacuum reconstruction, and control time correlations for enough observables to cover the relevant states. In physical time $`t=ad`$, an exponential rate $`\gamma(a)`$ per lattice step becomes $`\gamma(a)/a`$. The conjecture concerns a single fixed lattice model and supplies no control of that quantity, or of the observables and normalizations, along a continuum tuning. [Jaffe and Witten, §§4–5](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) · [Continuum scaling in these notes](../cycle-02.md)
