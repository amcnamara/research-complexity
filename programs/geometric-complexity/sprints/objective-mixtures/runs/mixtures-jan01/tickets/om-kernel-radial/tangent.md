# Prefix volumes after centering at a word contact

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · improvement to [the elementary profile count](interior.md).** For the specific centered $L$ of [the price comparison](radial.md#domain-and-premises), the stronger bounds are
```math
 \begin{aligned}
     D,\ J,\ \mathrm{xc}(L)&\ \ge\ \Omega(d^3\log n),\\[0pt]
        s&\ \ge\ \Omega_P(d^3)
          \quad\text{on each of the two paid sets of (18) at } b\le n^P .
 \end{aligned}                                                         \qquad (21)
```
Here $`d=\binom k2`$ and $D$ is the **minimum over all shifts**, including zero. For positive shifts the width bound holds already at fixed singles in **any neighborhood of each of the first two [contact centers](contacts.md#the-centers-and-the-claim)**. The uniform-row rescaling and feasibility conclusions of [the earlier result](interior.md#equal-averages-and-an-individual-mixture) still apply. These are polynomial lower bounds even on a family with a polynomial payment.

The prefix argument is due to [DUAL, sections 2–4](../om-dual-losers/volume.md#2-prefixes-in-a-fixed-optimizer-region) at `700ee43c77b819e7151c358449b89f45ed569bf9`. That proof is for the uncentered body, a hyperplane of tight masks and boundary-only winners. Here every vertex wins on an open set. In particular we cannot count missing endpoints as in the [later contact argument](../om-dual-losers/contact.md#2-a-new-inequality-beyond-each-edge) at `f1b87864983e3a38c79374621cf80d03c950fbcd`. The new steps are to remove the first round exactly at each rational center and bound the number of remaining directions in the smaller space of actual fixed-single changes. This makes the bound independent of the radius of the neighborhood.

## A large cube at the contact

Fix the label set $V$ of the center and use $`m=|V|`$. Reserve the first three labels in each of $V$ and its complement, or the whole part if smaller. Retain $k-6$ of the others. Put
```math
                 p=\binom{k-6}2=d-O(k).
```
Use all edges between retained labels as data indices. For a data edge $ab$, take $u$ to be the first reserved label in the part of $a$ and $v$ the second in the part of $b$, ordering $a,b$ with the marked part first in a mixed pair. The four-mask change in [the elementary count](interior.md#many-contacts-with-fixed-singles) has coefficients $`+1,+1,-1,-1`$ at the pair indices $`ab,uv,au,bv`$, respectively. For a center of the first kind use the two-hit layer, and for the second kind use the zero-hit layer. If data occur in a part, the selected count there is between two and its size minus two, for sufficiently large $r$. Thus the fixed remaining labels of each four-mask change exist for pairs in one part and for mixed pairs. Other pair entries and all singles are unchanged.

Write $B$ for this $`d\times p`$ array, one column per data edge. Its data submatrix is the identity. Two untouched pair entries $g,h$ have different center values. Indeed the center has constant entries within each pair type and cannot be uniform because it has a tight nonzero form. In a part with at least three reserved labels an edge from the third to the first is untouched. A two-label part has no data, so its own pair is untouched. A cross edge using the third reserved label of the larger part and a reserved label of the other is untouched too.

For the center $`w_*`$ set
```math
           Q=2m(m-1)(k-m)(k-m-1),\qquad a=Q w_* .
```
The array $a$ is integral with entries in $[0,Q]$ by the two uniform layers. Here $`Q\le n^4`$. The full cube
```math
            w(z)=w_*+\tau Bz,\qquad z\in[-1,1]^p
```
consists of actual mixtures for any sufficiently small positive $`\tau`$, using the corresponding four-mask changes in the weights. Every layer weight remains positive. Take this cube inside the relative ball $W$ of [the previous proof](interior.md#many-contacts-with-fixed-singles). Shrink $`\tau`$ so that only vertices already winning at $`w_*`$ can win in the cube. This is possible by finiteness, regardless of how small the strict gaps are.

## Removing the first round

Use exactly the common label on each closed chart cone proved in [the centered construction (4)](../om-kernel-boundary/center.md#a-basis-on-this-chamber) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa` with its stated V4 premise. In particular the fixed integers give $`R_i=q_i R_{i-1}-\alpha_i v_i`$ with $`\alpha_i=\|R_{i-1}\|_\infty`$, $`q_i\ge1`$, $`\|v_i\|_\infty\le q_i`$, and $`C\|R_i\|_\infty\le \alpha_i`$, with $`C=2(8H_0+1)`$, $`H_0\ge2n^8`$ and $C$ polynomial. Zero padding is removed. A signed pivot attaining each maximum is fixed on the cone by linearity of the maximum there and equality at an interior point. Eliminated coordinates stay zero. No residual description on any larger input family is needed.

Fix a winning vertex whose cell in the cube has positive $p$-volume. Let $j$ be its least pair coordinate and $i$ the first pivot index in original pair notation. Since the first input $`A_j w=(w_b-w_j)_{b\ne j}`$ is nonnegative on this cone, $i$ is a greatest pair coordinate. Thus at the center
```math
            U=a_i-a_j
               =\max_b a_b-\min_b a_b\in[1,Q],
```
with indices on $a$ denoting pair entries. Put $`b=A_j a`$. The first residual at $`w_*`$ multiplied by $Q$ is $`q_1 b-U v_1`$, integral and of maximum norm at most $`U/C\lt1`$. Hence it vanishes. Throughout the cell the first residual is exactly
```math
             R_1=\tau q_1 Zz,\qquad
             Zz=A_j Bz-\frac{(A_j Bz)_i}{U}b .                          \qquad (22)
```
Divide subsequent residuals and scales by $`\tau q_1`$. They now start at $Zz$. This step eliminates all dependence on $q_1$ and the radius. Only the choice $`(i,j)`$ remains, with at most $d^2$ possibilities.

## The variation space and its integer equations

The matrix $Z$ has rank $p$, entries in $`U^{-1}\mathbb Z`$ and $`\|Zz\|_\infty\le4p`$ on the cube since $`\|b\|_\infty=U`$. To see the rank put zero back at $j$, writing $Y$ for the resulting vector. It equals $`Bz+t\mathbf1+s a`$ for some real $t,s$. Since $`a_g\ne a_h`$, the following identities determine the data coordinates,
```math
               s=\frac{Y_g-Y_h}{a_g-a_h},\qquad
               z_f=Y_f-Y_h-s(a_f-a_h) \quad(f\text{ a data edge}).
```
The equations $`Y_i=0`$ and
```math
                 Y_l-Y_h-s(a_l-a_h)=(Bz)_l
                       \quad(l\text{ any pair index})                   \qquad (23)
```
after these substitutions define exactly the image of $Z$. Indeed $`Y_j=0`$ by insertion and then $`Y_i=0`$ fixes $s$ from (22). After clearing $`a_g-a_h`$, each defining equation has integer norm at most $`4(p+1)Q\lt C`$. For each equation, if it vanishes on the current residual, applying it to the recurrence at a point of positive scale forces it to vanish on the integer direction. Otherwise the next residual would have evaluation of magnitude at least the current scale, impossible by contraction and the norm bound. Thus all subsequent directions and residuals are in this $p$-space until termination.

On a positive-volume cell the post-first description has at least $p$ rounds with nonzero scale on a common generic subset. Indeed one can choose a point in the cell outside each proper linear zero locus of a scale on it. If fewer rounds sufficed identically, the common direction list would span the initial $Zz$ there with fewer than $p$ vectors, contradicting rank. Each successive pivot coordinate is independent of its predecessors on the image of $Z$, since the corresponding residual in that image is nonzero there and zero at all earlier pivots.

## Volume in the original cube

Use normalized Lebesgue volume on $`[-1,1]^p`$. Renumber the subsequent rounds from one. For a prefix of length $`1\le h'\le p-1`$ put
```math
      P_{h'}=\prod_{\nu=1}^{h'}q_\nu,\qquad
      Q_{h'}=\prod_{\nu=1}^{h'}q_\nu^{p-\nu},\qquad
      S_{h'}=\sum_{\nu=1}^{h'}(p-\nu).
```
For a fixed chart and signed prefix pivots, complete the pivot indices to a list of $p$ independent coordinates on the image of $Z$, using a fixed choice for that prefix. The map from $z$ to those coordinates of $Zz$ has absolute determinant at least $`U^{-p}`$ by integrality after clearing $U$. At round $`\nu`$ output the signed pivot and update the remaining coordinates. This contributes determinant $`q_\nu^{p-\nu}`$. The final coordinates are the $`h'`$ scales and the $`p-h'`$ remaining projected entries of the last residual. The scales have absolute bounds $`4p C^{1-\nu}`$, and the remaining entries $`4p C^{-h'}`$. Taking the whole bounding box gives volume at most
```math
         A C^{-S_{h'}}/Q_{h'},\qquad A=(4pQ)^p.
```
This uses $`h'(h'-1)/2+h'(p-h')=S_{h'}`$.

For a fixed tuple of denominators there are at most $`d^2(2d)^{h'}`$ chart and signed pivot choices, including the original first pivot. At round $`\nu`$ the selected coordinates of the integer direction are zero on earlier pivots and have value $`\pm q_\nu`$ on the pivot with the prescribed sign. The other $`p-\nu`$ coordinates are integers of magnitude at most $`q_\nu`$. These choices determine the entire direction in (23). The direction count is therefore at most $`3^{S_{h'}}Q_{h'}`$. In particular there is **no additional multiplicity** from alternative signal copies with the same data. As in the [prefix volume proof](../om-dual-losers/volume.md#3-the-determinant-and-the-count-cancel-once), this count cancels the denominator once, in the union estimate only.

Set
```math
        J_0=1+p^2\ln C,\qquad
        B_0=2p A d^2(2d)^p J_0^p,\qquad L_{h'}=(C/3)^{S_{h'}}/B_0.
```
The number of positive denominator tuples of product at most $`L_{h'}`$ is zero when this is below one and otherwise at most $`L_{h'} J_0^{h'-1}`$. Sum the last-coordinate bound by division over the other coordinates and use the harmonic bound. Thus the union of all prefix boxes at this length with such a small product has volume at most
```math
       A d^2(2d)^{h'}(3/C)^{S_{h'}} L_{h'} J_0^{h'-1}
                            \le 1/(2p).
```
Discard all these unions and the zero-volume cells. At least half the cube remains. For every winning cell covering a remaining point, its common description satisfies
```math
       Q_{p-1}=\prod_{h'=1}^{p-1} P_{h'}
          \gt (C/3)^E B_0^{-(p-1)},\qquad
       E=\sum_{h'=1}^{p-1}S_{h'}=\frac{(p-1)p(2p-1)}6 .
```
A profile on the cube is a vertex reading modulo agreement throughout the cube. All vertices giving one profile have **the same closed cell** in the cube. One representative suffices to bound its volume. Consequently at least
```math
                      \frac{(C/3)^E}{2 A B_0^{p-1}}
```
different open winning profiles occur. Avoid identically tied duplicates by keeping one representative per profile. Choose generic points within these open cells avoiding other ties, and if necessary retain a single weak pair order as in [equation (20)](interior.md#many-contacts-with-fixed-singles), losing a factor at most $d^d$. The remaining number $N$ satisfies
```math
                 \log_2 N\ge E\log_2(C/3)-O(d^2\log n).
```
Here $`\log A,\log B_0=O(d\log n)`$. This proves (21) by the same zero sets and [crossed payment argument](interior.md#changes-on-two-paid-sets), taking $W$ there to be the actual weight cube. Its center is interior relative to that cube, as needed for the rescaling. At shift zero use [the exact unshifted rank](radial.md#zero-and-bounded-shifts), exponentially large.

## Checks and limitations

[Tangent.lean](Tangent.lean) checks the cleared integer gap implication, first round cancellation, two-reference coordinate identity and box exponent. Lean 4.19.0 at trust zero with warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. [tangent.py](tangent.py) uses [the layer entries](contacts.py) to verify 144 centers at $`4\le r\le12`$, 32,652 four-mask directions and 120,726 coordinate identities with extremal pivot displacements. Run with `python3 -B tangent.py` in this directory. No selection of an external comparison label is assumed in these checks. The dimension, transfer of the regional premise, volume estimates and asymptotics are by hand. The earlier calculation and its source comparisons are credited in [DUAL's note](../om-dual-losers/volume.md#verification-and-limits). Independent verification and priority for the centered application remain open.
