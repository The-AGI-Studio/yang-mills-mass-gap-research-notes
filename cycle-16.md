# Cycle 16. Does the chain bound survive on a ring?

We joined the ends of the model chain and tested how changing neighboring interactions affects two spins that now have two paths between them. The error still fell exponentially with distance, with a larger bound, while a reward for aligning the whole ring broke that bound. This calculation concerns a spin model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation.** [Open-chain calculation](cycle-14.md) · [Periodic-chain script](periodic_chain.py)

## Two paths on a ring

Take a ring of $`L\ge3`$ spins with no external field, with the same nearest-neighbor interaction as in Cycle 14. The two paths between the spins have lengths $`d`$ and $`e=L-d`$, with $`1\le d\le e`$. The bonds have the weights of independent signs with mean $`b`$ conditioned on their total product being $`1`$. The conditioning is needed because the last bond closes the ring. It has indicator $`(1+P)/2`$, where $`P`$ is the total product. Multiplying that indicator by the product along the shorter path gives the sum of the products along the two paths, divided by two. The two spin means vanish, so their covariance is

```math
C_b(d,e)=\frac{b^d+b^e}{1+b^{d+e}},\qquad
C_b(d,e)-b^d=\frac{b^e(1-b^{2d})}{1+b^{d+e}}.
```

The second path contributes an error between zero and $`b^e`$. For $`0\le x,y\le1`$, the function $`(x+y)/(1+xy)`$ is nondecreasing in either input. Its change when $`x`$ rises to $`x'`$ is $`(x'-x)(1-y^2)/[(1+x'y)(1+xy)]`$, and exchanging the variables gives the same statement for $`y`$. Thus the change from $`b=1/4`$ to $`b=1/2`$ is nonnegative. Using $`e\ge d`$ in the numerator gives

```math
0\le C_{1/2}(d,e)-C_{1/4}(d,e)\le 2\cdot2^{-d}.
```

The prefactor is independent of the circumference. The open-chain prefactor $`1`$ fails already at $`L=8`$, $`d=4`$, where the error is $`1965600/16843009>1/16`$. At antipodes, where $`e=d`$, the change divided by $`2^{-d}`$ tends to $`2`$ as $`d`$ grows. The second path can therefore matter at the scale of the estimate even though the exponential rate survives.

## A whole-ring control

Mix the original $`b=1/4`$ law with weight $`1/16`$ on the two aligned configurations with equal weights. This is the normalized effect of rewarding the aligned event in the action, as in Cycle 14. The added covariance is $`(1-C_{1/4}(d,e))/16`$. Since $`C_{1/4}(d,e)\le 2\cdot 4^{-d}\le1/2`$, the global error is always at least $`1/32`$. At $`L=16`$, $`d=8`$, the nearest-neighbor error is $`2190433190400/281479271743489`$ and the whole-ring error is $`4294836225/68719476752`$. The periodic envelope there is $`1/128`$. The nearest-neighbor change fits it and the whole-ring change exceeds it.

Run `python -B periodic_chain.py` for the exact spin enumeration. Run `python -B periodic_chain.py --expect-open-envelope` to require the smaller open-chain bound and reproduce its failure at the eight-site antipodes.
