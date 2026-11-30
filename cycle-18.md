# Cycle 18. Winding-loop errors on a gauge cylinder

We wrapped a two-dimensional model strip into a cylinder and measured how two loops around it respond when the small squares between them change their interaction. The error from changing the squares fell exponentially, while rewarding the whole strip for being flat left a persistent error. The calculation concerns a finite lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation.** [Periodic spin-chain model](cycle-16.md) · [Exact link enumeration](winding_covariance.py)

## The intervening plaquettes

Use a cylinder of circumference $`w\ge3`$ lattice links and height $`T\ge1`$ plaquette rows, with periodic horizontal links and open ends at layers $`0`$ and $`T`$. Each link has sign $`-1`$ or $`1`$. The plaquette sign $`P_{r,x}`$ is the product of the four links around a square. Assign each configuration a weight proportional to the product of $`1+bP_{r,x}`$ over the plaquettes. This is the local plaquette interaction with $`b=\tanh J`$. The winding-loop sign $`W_r`$ is the product of all horizontal links at layer $`r`$. No end-loop sign is fixed.

Gauge-fix all vertical links to $`1`$ and all but one bottom horizontal link to $`1`$. The remaining bottom link is $`W_0`$. Every choice of $`W_0`$ and of plaquette signs determines one representative, by recursively multiplying bottom horizontal links by the corresponding plaquette signs to obtain the next layer. All link configurations contributing to a representative have the same weight, and the number per representative is constant. Thus the model has a uniform bottom sign independent of the plaquette signs, and those signs are independent with mean $`b`$. The uniform bottom sign makes each winding-loop mean zero.

For layers $`s<t`$, the product of the loops is the product of the plaquettes between them, because every interior link cancels in pairs. With distance $`d=t-s`$ and area $`m=wd`$, the covariance and its change under $`b=1/4`$ to $`b=1/2`$ are

```math
C_b(s,t)=b^m,\qquad E_{\mathrm{local}}(m)=2^{-m}-4^{-m}\le 2^{-m}.
```

The bound holds at every height containing the two loops, with prefactor one and factor $`2^{-w}`$ per layer. The same bound also implies the width-independent envelope $`2^{-3d}`$ for the stated widths. It concerns this pair of winding observables on the finite cylinder.

## The whole-strip control

Mix the $`b=1/4`$ law with weight $`1/16`$ on its conditional law given that every plaquette is $`+1`$. If the original flat-field probability is $`p`$, multiply the weights of the flat configurations by $`1+1/(15p)`$ and renormalize to get this mixture. The conditional law leaves both bottom winding signs equally likely, so the individual loop means still vanish. Every pair of loops has product $`+1`$ in the conditional law. Its added covariance is

```math
E_{\mathrm{strip}}(m)=\frac{1-4^{-m}}{16}\ge\frac{3}{64}\qquad (m\ge 1).
```

At width three and distance two, the local error is $`63/4096`$ and the whole-strip error is $`4095/65536`$. The whole-strip error exceeds the local envelope $`1/64`$. The bound for changing local plaquette weights survives increasing strip size, while the nonlocal change defeats it even with the individual loop means kept at zero.

Run `python -B winding_covariance.py` to reproduce the exact link calculations. The script checks 25 layer pairs across seven cylinders and compares gauge-fixed and unrestricted enumeration on two of them. Run `python -B winding_covariance.py --expect-whole-strip-decay` to require the local envelope for the whole-strip change and reproduce its failure.
