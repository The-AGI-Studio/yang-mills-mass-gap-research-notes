# A hand certificate for one fixed starting section

This appendix gives one complete numerical certificate behind [Cycle 51](fixed-start-block-influence.md). It uses the all-positive starting section and supplies one concrete pair of outside assignments for every nonzero matrix entry used in the 12 weighted row sums. It checks that one section by rational arithmetic; the Cycle 51 claim about all 32 sections still uses exhaustive exact computation.

30 November 2026. **Hand-checkable finite certificate.** [Finite model and theorem](../boundary-influence-z2-slabs.md#model-and-comparison-theorem) · [Exact enumerator](../computations/fixed_start_block_influence.py)

## Reading the table

Number the signs in layer $`\ell`$ by $`11\ell,\ldots,11\ell+10`$. In each layer the three consecutive blocks are the first two columns, the next two columns and the final column. They are numbered $`1,2,3`$ in layer zero, then $`4,5,6`$, $`7,8,9`$ and $`10,11,12`$ in later layers.

For a target block $`i`$ and source block $`j`$, the sets $`A`$ and $`B`$ list the outside signs made negative in two assignments; all unlisted signs are positive. The two assignments differ only inside source block $`j`$. If their unnormalized conditional weights are $`a_x`$ and $`b_x`$, the table records

```math
Z_A=\sum_x a_x,\qquad Z_B=\sum_x b_x,\qquad
N=\sum_x\left|a_xZ_B-b_xZ_A\right|.
```

The displayed entry follows by the definition of total variation,

```math
c_{ij}\geq \frac{N}{2Z_AZ_B}.
```

In fact these pairs attain the entries used by the exact calculation, but maximality is unnecessary for the lower certificate. Empty braces mean that every outside sign is positive.

Within layer $`11\ell`$ through $`11\ell+10`$, the first five sites are the arriving signs and the next six are the shared side signs. Cube $`j`$, for $`0\leq j<5`$, uses arriving site $`11\ell+j`$, side sites $`11\ell+5+j`$ and $`11\ell+6+j`$, and the arriving site of the same column from the previous layer. At layer zero this last sign is the fixed positive start. To compute a conditional weight, give each positive target sign weight 3 and each negative one weight 1. Keep each cube factor touching the target, with factor 5 if the cube's four signs have even negative parity and 3 otherwise. The other factors cancel when normalizing.

For a short example, take target block 9 and source block 6. The target sites are 26, 31 and 32. The touching factors use site sets $`\{14,25,30,31\}`$, $`\{15,26,31,32\}`$ and $`\{26,37,42,43\}`$. Read the target states as binary masks from 0 to 7, with bit zero for site 26 and a one for each negative sign. The two weight lists for the outside sets in the table are $`(1215,405,405,375,243,225,225,75)`$ and $`(729,675,675,225,405,135,135,125)`$. They sum to 3168 and 3104. The cross-difference sum is 4919056, which gives the entry $`799/3201`$.

| $`i`$ | $`j`$ | $`A`$ | $`B`$ | $`Z_A`$ | $`Z_B`$ | $`N`$ | certified $`c_{ij}`$ |
| ---: | ---: | --- | --- | ---: | ---: | ---: | ---: |
| 1 | 2 | $`\{11,12\}`$ | $`\{7,11,12\}`$ | 52992 | 49152 | 1274683392 | $`5763/23552`$ |
| 1 | 4 | $`\{7\}`$ | $`\{7,11,12\}`$ | 78336 | 49152 | 2187288576 | $`9889/34816`$ |
| 1 | 5 | $`\{7\}`$ | $`\{7,18\}`$ | 78336 | 64512 | 2168487936 | $`817/3808`$ |
| 2 | 1 | $`\{9,13\}`$ | $`\{1,9,13\}`$ | 270720 | 208512 | 20968243200 | $`1580/8507`$ |
| 2 | 3 | $`\{1,13,14\}`$ | $`\{1,9,13,14\}`$ | 183936 | 170880 | 15395880960 | $`10441/42631`$ |
| 2 | 5 | $`\{1,9\}`$ | $`\{1,9,13,14\}`$ | 270720 | 170880 | 26431488000 | $`1195/4183`$ |
| 2 | 6 | $`\{9\}`$ | $`\{9,20\}`$ | 355968 | 293760 | 45028638720 | $`377/1751`$ |
| 3 | 2 | $`\{15\}`$ | $`\{3,15\}`$ | 4128 | 3168 | 4810752 | $`87/473`$ |
| 3 | 6 | $`\{3\}`$ | $`\{3,15\}`$ | 4128 | 3168 | 4810752 | $`87/473`$ |
| 4 | 1 | $`\varnothing`$ | $`\{0,1\}`$ | 94464 | 73728 | 4432859136 | $`13361/41984`$ |
| 4 | 5 | $`\{0,23\}`$ | $`\{0,18,23\}`$ | 63744 | 59904 | 1881612288 | $`8507/34528`$ |
| 4 | 7 | $`\{0,1\}`$ | $`\{0,1,22,23\}`$ | 73728 | 47616 | 2048385024 | $`9261/31744`$ |
| 4 | 8 | $`\{1\}`$ | $`\{1,29\}`$ | 78336 | 64512 | 2168487936 | $`817/3808`$ |
| 5 | 1 | $`\{2\}`$ | $`\{1,2\}`$ | 376704 | 305280 | 47934996480 | $`1204/5777`$ |
| 5 | 2 | $`\varnothing`$ | $`\{2,3\}`$ | 432000 | 328320 | 93312000000 | $`25/76`$ |
| 5 | 4 | $`\{2\}`$ | $`\{2,12\}`$ | 376704 | 305280 | 47934996480 | $`1204/5777`$ |
| 5 | 6 | $`\{2,25\}`$ | $`\{2,20,25\}`$ | 282240 | 266112 | 37066014720 | $`19/77`$ |
| 5 | 8 | $`\{2,3\}`$ | $`\{2,3,24,25\}`$ | 328320 | 213120 | 41007513600 | $`206/703`$ |
| 5 | 9 | $`\{3\}`$ | $`\{3,31\}`$ | 355968 | 293760 | 45028638720 | $`377/1751`$ |
| 6 | 2 | $`\{4\}`$ | $`\{3,4\}`$ | 4896 | 3936 | 7907328 | $`143/697`$ |
| 6 | 3 | $`\{3,26\}`$ | $`\{3,4,26\}`$ | 3168 | 3104 | 4909056 | $`799/3201`$ |
| 6 | 5 | $`\{4\}`$ | $`\{4,14\}`$ | 4896 | 3936 | 7907328 | $`143/697`$ |
| 6 | 9 | $`\{4\}`$ | $`\{4,26\}`$ | 4896 | 3936 | 7907328 | $`143/697`$ |
| 7 | 4 | $`\varnothing`$ | $`\{11,12\}`$ | 94464 | 73728 | 4432859136 | $`13361/41984`$ |
| 7 | 8 | $`\{11,34\}`$ | $`\{11,29,34\}`$ | 63744 | 59904 | 1881612288 | $`8507/34528`$ |
| 7 | 10 | $`\{11,12\}`$ | $`\{11,12,33,34\}`$ | 73728 | 47616 | 2048385024 | $`9261/31744`$ |
| 7 | 11 | $`\{12\}`$ | $`\{12,40\}`$ | 78336 | 64512 | 2168487936 | $`817/3808`$ |
| 8 | 4 | $`\{13\}`$ | $`\{12,13\}`$ | 376704 | 305280 | 47934996480 | $`1204/5777`$ |
| 8 | 5 | $`\varnothing`$ | $`\{13,14\}`$ | 432000 | 328320 | 93312000000 | $`25/76`$ |
| 8 | 7 | $`\{13\}`$ | $`\{13,23\}`$ | 376704 | 305280 | 47934996480 | $`1204/5777`$ |
| 8 | 9 | $`\{13,36\}`$ | $`\{13,31,36\}`$ | 282240 | 266112 | 37066014720 | $`19/77`$ |
| 8 | 11 | $`\{13,14\}`$ | $`\{13,14,35,36\}`$ | 328320 | 213120 | 41007513600 | $`206/703`$ |
| 8 | 12 | $`\{14\}`$ | $`\{14,42\}`$ | 355968 | 293760 | 45028638720 | $`377/1751`$ |
| 9 | 5 | $`\{15\}`$ | $`\{14,15\}`$ | 4896 | 3936 | 7907328 | $`143/697`$ |
| 9 | 6 | $`\{14,37\}`$ | $`\{14,15,37\}`$ | 3168 | 3104 | 4909056 | $`799/3201`$ |
| 9 | 8 | $`\{15\}`$ | $`\{15,25\}`$ | 4896 | 3936 | 7907328 | $`143/697`$ |
| 9 | 12 | $`\{15\}`$ | $`\{15,37\}`$ | 4896 | 3936 | 7907328 | $`143/697`$ |
| 10 | 7 | $`\varnothing`$ | $`\{22,23\}`$ | 4512 | 3744 | 10174464 | $`184/611`$ |
| 10 | 11 | $`\{22\}`$ | $`\{22,40\}`$ | 4192 | 3744 | 7471104 | $`1216/5109`$ |
| 11 | 7 | $`\{24\}`$ | $`\{23,24\}`$ | 18624 | 14912 | 113025024 | $`4599/22601`$ |
| 11 | 8 | $`\varnothing`$ | $`\{24,25\}`$ | 20544 | 16704 | 212226048 | $`1919/6206`$ |
| 11 | 10 | $`\{24\}`$ | $`\{24,34\}`$ | 18624 | 14912 | 113025024 | $`4599/22601`$ |
| 11 | 12 | $`\{24\}`$ | $`\{24,42\}`$ | 18624 | 16704 | 148635648 | $`672/2813`$ |
| 12 | 8 | $`\{26\}`$ | $`\{25,26\}`$ | 1104 | 880 | 391680 | $`51/253`$ |
| 12 | 9 | $`\{25\}`$ | $`\{25,26\}`$ | 912 | 880 | 399360 | $`52/209`$ |
| 12 | 11 | $`\{26\}`$ | $`\{26,36\}`$ | 1104 | 880 | 391680 | $`51/253`$ |

## The 12 weighted inequalities

Take

```math
v=(10,9,3,15,17,8,13,19,11,6,11,8),
\qquad r=\frac{24595916}{24542067}.
```

Multiplying each certified entry by $`v_j`$ and adding across the row gives the following exact quotients. Entries absent from the witness table contribute zero.

| $`i`$ | certified $`(C_0v)_i`$ | $`(C_0v)_i/v_i`$ |
| ---: | ---: | ---: |
| 1 | $`56670889/5605376`$ | $`56670889/56053760`$ |
| 2 | $`5823807971918/635021016667`$ | $`5823807971918/5715189150003`$ |
| 3 | $`1479/473`$ | $`493/473`$ |
| 4 | $`2546806784439/167114415104`$ | $`848935594813/835572075520`$ |
| 5 | $`39601545851603/2190254368148`$ | $`39601545851603/37234324258516`$ |
| 6 | $`6202400/743699`$ | $`775300/743699`$ |
| 7 | $`2266955841071/167114415104`$ | $`2266955841071/2172487396352`$ |
| 8 | $`3800632654673/199114033468`$ | $`3800632654673/3783166635892`$ |
| 9 | $`24595916/2231097`$ | $`24595916/24542067=r`$ |
| 10 | $`1568728/240123`$ | $`784364/720369`$ |
| 11 | $`1634399659/140261806`$ | $`1634399659/1542879866`$ |
| 12 | $`42226/4807`$ | $`21113/19228`$ |

Direct cross-multiplication shows that every quotient in the last column is at least $`r`$, with equality in row nine. This certifies $`C_0v\geq rv`$ for the all-positive starting section.

## Scope

The table certifies one of the 32 starting sections. The exact enumerator applies the same construction to every five-bit starting mask and checks all 12 row inequalities for each mask. This note has not proved a symmetry identifying those remaining matrices with $`C_0`$. A completely software-free certificate for the all-section claim would therefore need the analogous witnesses for the other 31 masks. The inference from $`C_sv\geq rv`$ to failure of the vanishing-powers premise is the analytic argument in the [Cycle 51 note](fixed-start-block-influence.md#the-hypothesis-that-fails).
