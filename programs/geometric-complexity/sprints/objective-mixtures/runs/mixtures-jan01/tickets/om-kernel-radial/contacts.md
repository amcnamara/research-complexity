# Neighborhoods at every normalized word contact

**KERNEL · [slack](../../../../../../OBLIGATIONS.md).** There are exponentially many distinct normalized forms on the [specific centered body](radial.md). Here is one dictionary of polynomial width handling a full relative neighborhood of a tight point for **every form at once**. It also handles neighborhoods of the uniform missing-label rows that [obstruct interpolation from low rank](incidence.md#where-chamber-interpolation-stops). These are proper parts of the [actual mixture family](../../../../MODEL.md). The sole geometric premise is the one in [the price comparison](radial.md#domain-and-premises).

## The centers and the claim

Use $`k=3r,\ r\ge3,\ d=\binom k2`$ and $`\epsilon=1/(4dn^4)`$. For the following label sets $V$, put $`m=|V|`$. The centers $`w^V`$ are pair frequencies under the indicated distributions on the original masks. The kind of center is kept implicit.

1. For $`2\le m\le 2r`$, take half the uniform mixture of masks hitting $V$ once plus half the uniform mixture of masks hitting it twice.
2. For $m=2$, use the same convention with zero and one hits.
3. For $`1\le m\le k-r-2`$, use the uniform mixture of masks missing $V$.

Take all $`w\in P`$ of distance at most $`\epsilon`$ in maximum coordinate norm from any of these centers, and their entire segments from $o$. **One common positive dilation** of $L$ gives polynomial nonnegative rank on this union for all $`G_x+\gamma T_l`$. In particular we pay the radial columns with one shift by [the first half of (2)](radial.md#equality-of-orders). All the bodies, words, ties and actual losing deficits are retained.

## Which forms occur

The set of distinct $c_l$ consists exactly of the normalized pair readings and the normalized mode $01$ words on sets of sizes $2$ through $2r$, merging identical forms.

For exhaustion, every $c_l$ must be extreme in the convex hull of normalized forms. Otherwise equality to the least normalized value throughout its full cell would make every positive constituent identical there, hence identical everywhere. The modes $00,11,10$ are sums of pairs and possibly singles, and singles are nonnegative combinations of pairs. For mode $01$ the loss for $j$ hits is $`g(j)=(j-1)(j-2)/2`$. The empty set gives a constant. A singleton gives an absence indicator, a nonnegative multiple of the sum of the absent-pair indicators incident to that label. Absent pairs are exactly the mode $01$ losses on two labels. For $`m\ge 2r+1`$, put $`z=m-2r-1`$ and let $q$ count absent labels outside the set. Then
```math
       j=1+z+q,\qquad g(j)=\binom z2+zq+\binom q2 .
```
This is again a nonnegative sum using constants, absent singles and absent pairs. Constants themselves are sums of pair readings up to scale. Normalizing any such nonzero sum gives a convex combination.

For occurrence, at a center of the first kind the only nonzero forms vanishing there equal the indicated $01$ form. In fact every pair occurs in at least one of the two layers, so only mode $01$ needs checking. Write $a,b$ for the numbers of labels of a second word inside and outside $V$. Its hit count must always be one or two.

* If $`a\ge2`$, the two-hit layer forces $b=0$, and the one-hit layer forces $a=m$.
* If $a=1$, choose an unmarked inside label in the one-hit layer. To avoid zero hits one needs $`b\ge(k-m)-(r-1)+1\ge2`$. Choosing the marked label and two marked outsiders then gives at least three hits.
* If $a=0$, the two-hit layer requires $`b\ge(k-m)-(r-2)+1\ge3`$. For $`r\ge4`$ the one-hit layer can then take three marked outsiders. For $r=3$ one needs every outsider. In that case $`g(3-j)=g(j)`$ and the forms coincide.

For the second kind every pair except the specified pair occurs. All labels occur. A $01$ word avoiding zero hits on the zero-hit layer must contain at least $`k-2-r+1`$ outsiders, allowing at least three hits there. Thus the only nonzero forms vanishing are the specified pair. Every vertex winning at a center of the first two kinds now has its indicated normalized form by (8) of [the centered basis tests](../om-kernel-boundary/tests.md#a-common-minimum-on-every-closed-cell). Compare [the tight hyperplane argument](../om-dual-losers/payment.md#5-why-a-separate-payment-costs-exponentially-much), which suffices for $`2\le m\le r`$ on its own test. The two-layer check here also covers larger sets and does not require that the tight masks span a hyperplane.

At a center of the third kind, **every** mode $01$ word has positive loss. Among $`k-m\ge r+2`$ available labels a word avoiding zero hits needs at least three, so it also permits at least three hits.

For all three kinds, every positive center loss is at least $`1/(2d)`$. To see this on a single layer, permute the labels preserving $V$ setwise. The translates of a nonzero restricted loss have span of dimension at most $d$ since the pair functions span. The group is transitive on the layer, so the supports of any basis of translates cover it. The supports have equal size and the values are nonnegative integers. The layer average is at least $1/d$ when positive. Taking the mixture of layers gives the bound.

## A dictionary for the whole union

Choose a covering center for each row. Split rows only by kind and size, at most $O(k)$ choices. The three modes other than $01$ can always use the $d$ pair columns and the lift factors of $T$. We give the remaining argument for mode $01$.

Write $v_i$ for membership in the chosen $V$. At a center the singles on the two parts are $`\mu/m`$ and $`(r-\mu)/(k-m)`$, respectively, where $`\mu`$ is $3/2$, $1/2$ or zero according to kind. Their difference has magnitude
```math
             \frac{|3\mu-m|r}{m(k-m)}\ge\frac{1}{5r}.
```
Changing the row by at most $`\epsilon`$ changes a single by at most $`(k-1)\epsilon/(r-1)`$, preserving strict separation. At each column $l$ use a fixed weak order of singles on $N_l$, which exists by the centered sign argument for $`(r-1)(p_i-p_j)`$. Take the first $m$ indices in the order corresponding to the higher or lower group, as appropriate. Write $U$ for that column set and $u_i$ for its bits. It has the prescribed size even when the column loses.

By [the cutoff subtraction argument](incidence.md#the-cost-of-changing-label-representatives), each direction of $`v_i\ne u_i`$ is a rectangle $R$ for which $`K T-\mathbf1_R`$ has polynomial width, at some common multiple for that rectangle. Indeed the actual two groups have strict order, and the same preceding-index count (7) applies on the $k$ singles. Use vertices of the finitely many closed intersections of each box, $P$ and each winning chamber for the finite-row convention. Interpolate on each intersection after the argument. Equivalently the singles here have a uniform positive separation on the boxes.

For fixed kind and size each pair entry of $w^V$ depends only on the two membership bits, so is a polynomial of degree at most two in those bits with coefficients independent of $V$. The same holds for the coefficients of the $01$ loss $G_V$ itself on the first kind. Consequently the following two corrections are polynomial sums of signed products supported on the above disagreements,
```math
      G_x(w^V)-G_x(w^U),\qquad
      G_U(\Delta)-G_V(\Delta),\qquad \Delta=w-w^V .                  \qquad (12)
```
The second is needed only for the first kind. Here and below evaluation on a difference means subtraction of actual readings. For each pair use $`v_iv_j-u_i u_j=(v_i-u_i)v_j+u_i(v_j-u_j)`$. The other factors are on the row side for $`\Delta`$, and on the column side for the coefficients of word $x$. Any column restriction is allowed. By [supported subtraction](incidence.md#finite-rows-and-shared-subtractions), adding a common multiple of the genuine deficit pays every term.

Now fix the column $`(x,l)`$. If $`G_x(w^U)\gt0`$, use the base term
```math
                        G_x(w^U)+G_x(\Delta).
```
This has a common nonnegative factorization. In pair coefficients $`G_x(w)=\sum_i b_i(x)w_i`$ with $`\sum_i|b_i(x)|\le n^4`$ by [the direct display](../om-kernel-boundary/center.md#a-fixed-comparison-on-differences). Give the constant row the column weight $`G_x(w^U)-\epsilon\sum_i|b_i(x)|\ge 1/(4d)`$, and use the $2d$ nonnegative rows $`\epsilon\pm\Delta_i`$ with the positive and negative parts of $b_i(x)$. The first correction of (12) returns exactly $G_x(w)$.

If $`G_x(w^U)=0`$, we are in the first kind and $`G_x=G_U`$ by the contact proof. Use the single nonnegative row $G_V(w)$, where $V$ is still the **row's** chosen set. It equals $`G_V(\Delta)`$. Add both corrections in (12) to get $G_x(w)$, including when it vanishes exactly. This step permits arbitrary rates of departure from a tight face. It has no positive lower bound hypothesis on $G_V(w)$.

Sum the shift payments, raise to one common positive dilation using plain lift factors, stack the polynomially many row classes and interpolate, including the segments by [equation (3)](radial.md#equality-of-orders). This is a single dictionary. No step duplicates it over all the sets $V$.

## Scope and verification

The incidence second moment at the first two kinds of center has full rank. A linear relation vanishing on the masks forces its coefficients constant separately on the two parts by exchanges within layers, then both constants zero by the two distinct hit counts. For the third kind the rank is $k-m$ by exchanges on the remaining labels. Thus the argument reaches high-rank contacts. It does not cover all directions on a tight face, even one having a unique tight normalized form. Every pair is absent on some mask at each center, by the allowed hit counts and available outside labels. Applying the same layer argument to one minus a pair reading shows that every coordinate is at most $`1-1/(2d)`$ at every center, hence at most $`1-1/(2d)+\epsilon`$ throughout the union including the segments. Mix a center of the first kind with a pure one-hit mask, keeping an arbitrarily small positive weight on the center. Its unique tight normalized form persists, it still has full incidence rank and a pair frequency tends to one.

[contacts.py](contacts.py) verifies 217,917 layer cases by exact arithmetic for $`3\le r\le16`$, including 271 nonzero tight cases and 216,582 positive ones, and checks 812 absent-label identities. The first two kinds are checked up to permutations of labels within the two parts, identifying modes $00$ and $11$. This is separate from the [Lean checks](Comparisons.lean) on the subtraction algebra. The classification, orbit support bound, uniform signs and joint extension are hand arguments. Independent verification and priority are open.
