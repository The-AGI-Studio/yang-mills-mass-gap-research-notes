# Cycle 28. Widen the slab to two cubes across

We widened the model slab to two cubes across and measured how much tuning changed the correlation between two inside faces. The previous decay bound held in all 7,776 tested cases, and a matched boundary case exceeded it. The calculation gives evidence about this finite lattice gauge model, and the Yang–Mills mass gap remains open.

30 November 2026. **Classification: exact model computation.** [The one-cube-wide interior estimate](cycle-26.md) · [Exact calculation](wide_slab_tuning.py)

## Two cubes share a face

The open $`2\times1\times L`$ slab has $`2(L+1)`$ cross-section plaquettes and seven longitudinal faces in each layer, for $`N=9L+2`$. Each layer has six outer side faces and one shared face. Both cubes in a layer constrain the product of their six face signs to $`1`$.

The link model gives those constraints and no additional ones here. Fix all longitudinal links and five bottom links on a spanning tree of the six bottom vertices to $`1`$. The two bottom face signs determine the two remaining bottom links. The seven longitudinal face signs in a layer then give the seven upper links from the lower ones. The two cube constraints force the correct upper face signs. Each allowed face assignment therefore has one such representative, with constant gauge multiplicity because the vertex graph is connected.

For lower signs $`s=(s_1,s_2)`$ and upper signs $`t=(t_1,t_2)`$, write $`X=s_1t_1`$ and $`Y=s_2t_2`$. If the shared-face sign is $`w`$, the two triples of outer side signs must have products $`Xw`$ and $`Yw`$. A face sign $`f`$ carries weight $`1+bf`$. After summing each triple at its prescribed product and then summing $`w`$, the longitudinal kernel, divided by $`32`$, is

```math
K_b(X,Y)=1+b^4(X+Y)+b^6XY.
```

The $`XY`$ coefficient is $`b^6`$. Two independent one-cube-wide strips would give $`b^8`$. In particular the two-by-two table of $`K_b`$ in the variables $`X,Y`$ has determinant $`4(b^6-b^8)`$, equal to $`3/64`$ at $`b=1/2`$. The exact check includes this coupling.

## Measuring an interior pair

Index the four states by $`(+,+),(+,-),(-,+),(-,-)`$. Put $`H_b(t)=(1+bt_1)(1+bt_2)`$ and set $`A_{s,t}=H_b(t)K_b(s_1t_1,s_2t_2)`$. For lower and upper boundary multipliers $`u,v`$ and planes $`i<j`$, the joint table is

```math
J=\mathrm{diag}\big((uH_b)A^i\big) A^{j-i}\mathrm{diag}\big(A^{L-j}v\big),
```

where $`uH_b`$ denotes entrywise multiplication. To measure the two plaquettes on one strip, sum over the sign of the other strip at both planes. This leaves a two-by-two table, whose determinant times four divided by its squared total is the covariance. The script uses integer weights for every rational $`b=p/q`$.

## Results and the boundary control

For each interior pair in slabs of lengths $`3,4,5,7,9,12`$, we varied the two end weights independently among six choices and tested both strips. The choices include free ends, pinned ends, a weight supported on equal signs, and two strongly biased weights. All $`7{,}776`$ comparisons between $`b=1/4`$ and $`b_L=1-1/(9L+2)`$ fit the old bound $`(12/5)(3/5)^d`$ at separation $`d=j-i`$. At separations of at least two, the largest tested error divided by its bound was about $`0.006145`$. This is a finite sweep. A width-two estimate uniform over lengths, boundary weights and couplings remains open here.

The matched stress case fixes $`u=(1,1,256064,256064)`$, $`v=(1,1,262144,262144)`$, $`d=2`$, and compares $`b=1/4`$ with $`b=2000/2001`$ on the first strip. With one outer layer on each side the error is about $`0.0000124674`$. With both outer layers removed, leaving the same measured separation, weights and couplings, the error is about $`0.908955`$, above the threshold $`108/125=0.864`$. The stress comparison fixes both values of $`b`$. The volume tuning is tested separately.

Run `python -B wide_slab_tuning.py`. Twelve direct sums of the seven longitudinal face signs and three gauge-fixed link enumerations match the transfer entries. Add `--expect-boundary-bound` to reproduce the failed extension of the interior bound to the boundary pair.
