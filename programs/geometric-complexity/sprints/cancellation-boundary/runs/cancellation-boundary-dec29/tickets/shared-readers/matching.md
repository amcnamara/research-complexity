# Matching controls with shared prices and common additions

## All sign words at once

Work in the perfect matching endpoint of [the same host](../one-host/width.md#controls-on-the-inference) at `40124242ad92d2a35a4b3fbfcd0c7ecbf5dfa20e`. Use $r$ disjoint blocks of $`K_{3,3}`$ missing edge $`(1,2)`$, with forced disjoint padding pairs as needed. The four permutations have diagonal triples $`(x,y,xy)`$. All allowed edge prices remain available. For each block denote the four complete scores by $`s_{00},s_{01},s_{10},s_{11}`$ after the fixed linear expansion of the host. Each sign exposes equality or opposition of $`x,y`$ by scoring $`2xy-x-y`$ or its negative. For all $`2^r`$ words jointly the only local nonlinear values needed are

```math
 \max(s_{00},s_{11}),\qquad \max(s_{01},s_{10}) .
```

Use one physical copy per distinct block and requested sign, even when the outputs recombine. An arbitrary sublist of $k$ words takes at most $2r$ binary maxima at depth one and $`O(r+kr)`$ affine entries for scoring and totals, after the common price expansion. For all words the partial sums can instead be shared on a binary tree of prefixes with $`O(2^r+r)`$ entries. Full enumeration costs at least the number of listed outputs. At each comparison keep both alternatives on a tie. Products of these local sets give all maximizing labels. Coefficients have constant magnitude, indices take logarithmic bits in the output graph size, and $B$-bit integer prices need $`O(B+\log m)`$-bit totals on the host. A graph asking only for values need not print labels.

With **no** outer maxima and no LP allowance the minimum observation rank at unit error is exactly the number of distinct block and sign pairs used. In general for a tuple of supports this minimum is the dimension of the sum of their direction spaces. On any line in the observation kernel each output reduces to one affine function. The two limiting slopes at infinity of the support must coincide for bounded error, so the line annihilates all differences of points. Conversely observing a basis of the joint directions suffices up to affine translations with unrestricted processing. Here the two local directions project to $`(1,1)`$ and $`(1,-1)`$ on the first two diagonals. Distinct blocks are independent. Thus even two opposite words exhaust the possible rank $2r$. With a depth-one suffix and budget $2r$ the minimum is zero. These controls reject counting every word or every separately printed formula as a fresh set of hidden inputs. They lack the independent large correlation images of [the direct sum](joint.md).

## A direct sum for the supplied terms only

Add $`L\ge1`$ independent $`K_{2,2}`$ blocks to the same matching face. Fit $`6r+4L`$ rows in the endpoint, padding with forced pairs. Keep every edge price free. Write $`A_\sigma`$ for the matching face at sign word $`\sigma`$, including these unrestricted blocks. Use the polygon of [CANCEL](../deep-summand/depth.md) at `80dfffbf8b3a5cf27b68ccf956e3c5abeba09fd1` on the two competing edge coordinates of one row in each new block. For $`p\ge1`$ and $`M=2^p`$ let

```math
 H=\mathrm{conv}\{(i,(M-1)i-i^2):0\le i\le M,\ i\in\mathbb Z\},
 \qquad Q=H^L .
```

Insert zeros on every other coordinate. The diagonal exposes all of $Q$. Hence the supplied supports are $`h_Q`$ and $`h_{A_\sigma+Q}`$, the latter for any requested words. Both have ordinary lifts with $`O(L(p+1)+r)`$ inequalities by the folded polygon lift and the constant lists per matching block. The ordinary lift matters here. In the following rank test **no LP envelope** is granted.

In the graph model of [the direct sum](joint.md), set $`D=2L`$, $`\rho=\tfrac{1}{4}(8DB_0)^{-a}`$ and $`C=(1+B_1)^d`$. If

```math
 M\rho^2/16\ge 2C+2 ,
```

then **either supplied support alone** requires rank $`h\ge2L`$ at unit absolute error on all real prices. This holds for polynomial $`L,B_0,B_1`$ in $p$ and fixed depths at large $p$. Rank $2L$ suffices simultaneously for the whole list with a depth-one suffix of budget $`2r+L`$. Only the polygon inputs need enter the unrestricted part. In contrast the tuple of differences equals $`h_{A_\sigma}`$ and needs rank zero at those outer budgets.

### Proof on an affine box

Use normalized inputs $`(x_l,y_l)`$ in a box of radius $`1/4`$ about $`(0,3/2)`$ per block. Feed edge prices $`(3M x_l,3y_l)`$, setting the other prices to zero. In particular $`1\le y_l\le2`$. There is a subbox of radius $`\rho`$ on which the entire prepared vector is affine. Indeed, at each layer take a center uniformly in the concentric half of the current box of radius $R$ and seek radius $`R'=R/(8DB_0)`$. A nonconstant affine slot difference with maximum absolute slope $V$ can change sign on this smaller box only if its central value has magnitude at most $`DR'V`$. Conditioning on every coordinate except one attaining $V$, the excluded fraction is at most $`2DR'/R`$. Summing over at most $`B_0`$ comparisons leaves room. Constant comparisons, including ties, require no removal. Contract first maxima and repeat by height, with the [skip correction](../check-depth/review.md). This is an existence argument for a deterministic test.

If $`h\lt D`$, choose a kernel direction of the linear part of the observation on that box, normalized in maximum norm. Some block has components $`(c,d')`$ with $`\max(|c|,|d'|)=1`$. From the center change just the second coordinate of that block by $`\pm\rho/2`$ if $`|c|=1`$, or the first if $`|d'|=1`$. Choose the sign so that the new block center $`(x,y)`$ satisfies $`|cy-d'x|\ge\rho/2`$. Allow movement by parameter $u$ times the entire kernel direction for $`|u|\le\rho/2`$. This line stays inside the box and gives the same observation everywhere. All other blocks may move too.

On this block the real maximizer of the concave quadratic in the index is

```math
 I(u) =\tfrac{1}{2}\left(M-1+M\frac{x+cu}{y+d'u}\right).
```

It lies in $`[0,M]`$ and has derivative of constant sign and magnitude at least $`M\rho/16`$. Its range thus contains at least $`2C+1`$ consecutive integer indices. At each such sample the index is the unique optimum, and the loss from using a neighboring index is $`3(y+d'u)\ge3`$ by completing the square.

Take consecutive triples of samples in line order, advancing by two each time. On each triple the chord joining endpoint values exceeds the middle value by at least three. Indeed the affine branch of the middle winner is behind by at least three at both ends. Every other term, including the matching support if present, is convex and can only increase this gap. Any unit-error approximation must have a breakpoint inside the triple's open interval. This forces $C$ distinct breakpoints. But a fixed suffix on this line has at most $C$ **pieces**. On each current interval each visible affine comparison introduces at most one cut, and at each layer there are at most $`B_1`$ comparisons. This is a contradiction. The lower bound needs no accuracy guarantee on any internal value.

### Attainment and ties

For each competing edge pair $`(u,v)`$ use $`X=u+(M-1)v`$, $`Y=-v`$ and the support recurrence for the parabola points $`(i,i^2)`$ up to $`2^j`$,

```math
 S_0(X,Y)=\max(0,X+Y),\qquad
 S_j(X,Y)=2^j h_*+S_{j-1}(X-2h_*,Y),\qquad h_*=\max(0,X+2^jY).
```

It follows by comparing each $`i\le2^{j-1}`$ with its reflection $`2^j-i`$. Keep both on equality. This is the [fold recurrence](../deep-summand/depth.md#attainment-with-signed-binary-gates), reused here. Each polygon costs $`p+1`$ physical binary maxima and $`O(p^2)`$ additions with shared doublings, or $`O(p)`$ weighted operations with $`O(p)`$-bit coefficients. Totals on $B$-bit integral prices use $`O(B+p+\log(L+r))`$ bits. Each sum face retains the images of **all** pairs of maximizing points, including all decompositions at ties. The graph computes the polygon total once for all outputs. Subtracting that common term eliminates it exactly even at ties. An arbitrary approximation to the difference does not need to approximate the two terms.

## Relation to witness sharing

[RED's comparison](../witness-transfer/scope.md) at `70f2703fdc5adf744744c144b47acab0fff42128` retains the common domain on which witnesses for every translated vertex must be given by affine rules. Its [added block copies](../witness-transfer/groups.md) can be exchanged, changing that cost with the placement. Short signed minimum computations can also represent many affine cases. The present scalar tests allow a shared signed graph and charge its physical maxima once. They impose no rule translating witnesses, no alignment of their labels across outputs and no common choice of a maximizing lift. An exchange preserving the scalar difference leaves the tests unchanged. Conversely the scalar graph gives no witness conversion. The [decoder example](overlap.md#a-failure-with-full-individual-ranks) changes what is observed and so can change the scalar test itself.

## Checks

[matching.py](matching.py) exhausts 13,122 sign and ternary edge-price cases in a three-by-three block with 2,538 ties. It checks 1,000 signed reuses, the recurrence against explicit lists through $`p=6`$ and 1,920 exact chord gaps for three factors at $`p=18`$. These are finite identity checks. The general box, breakpoint and rank proof here is by hand and does not use the candidate correlation inputs.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-readers
python3 -B "$d/matching.py"
```
