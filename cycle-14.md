# Cycle 14. How does changing a chain change its covariance?

We tested how two changes to a model chain affect the relationship between spins far apart. The change to neighboring interactions produced a decaying error at every chain length, while a change favoring alignment of the whole chain left an error that stayed positive. The model gives a way to test an action comparison, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation and conditional comparison.** [Separation-weighted error in Cycle 12](cycle-12.md) · [Exact check](chain_response.py)

## Changing the neighboring interactions

Take an open chain of $`L`$ spins $`\sigma_i`$ with values $`-1`$ and $`1`$, no external field, and an action proportional to the sum of neighboring products $`B_k=\sigma_k\sigma_{k+1}`$. In the convention with Gibbs weight proportional to $`\exp(J\sum_k B_k)`$, each bond has mean $`b=\tanh J`$. The initial spin is uniform and the bonds are independent: the initial spin and the sequence of bond values determine the whole chain. The spin means vanish. For spins $`i<j`$ separated by $`d=j-i`$ bonds, their covariance is

```math
C_b(d)=\mathrm{E}_b(\sigma_i\sigma_j)=b^d.
```

Varying $`J`$ differentiates this covariance into a sum of connected responses $`\mathrm{Cov}_b(\sigma_i\sigma_j,B_k)`$. Each bond outside the interval between the spins contributes zero by independence. For an inside bond, multiplying by it cancels one bond in the product, so the contribution is $`(1-b^2)b^{d-1}`$. The whole sum is $`d(1-b^2)b^{d-1}`$ at every chain length containing the pair. This is the separation dependence obtained by summing the local changes.

Change $`b`$ from $`1/4`$ to $`1/2`$. At any positive separation the covariance increase is

```math
0<C_{1/2}(d)-C_{1/4}(d)=2^{-d}-4^{-d}\le2^{-d}.
```

The factor and prefactor are independent of $`L`$. The enumeration checks the contributions of inside and outside bonds separately, as well as the finite covariance differences.

## A change whose error does not decay

Start with $`b=1/4`$ and let $`p`$ be the original probability that all spins align. Multiply the weights of those configurations by $`1+\varepsilon/[(1-\varepsilon)p]`$ and normalize, taking $`\varepsilon=1/16`$. This modifies the action through a term depending on the whole configuration. The new law is the original law mixed with weight $`\varepsilon`$ on the two aligned configurations with equal weights. The covariance increase is

```math
\varepsilon(1-4^{-d})\ge 3/64 \qquad (d\ge1).
```

At distance eight, the local change gave $`255/65536`$ and the whole-chain change gave $`65535/1048576`$, with both values reproduced on chains of nine and eleven spins. The latter exceeds the local envelope $`2^{-8}`$ and stays above a fixed floor at arbitrarily large separations. Run `python -B chain_response.py`. A comparable use of action interpolation for the blocked gauge measure would require bounds on the connected terms and their sum through the relevant limits.
