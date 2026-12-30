# Matching the grid bound with actual winning columns

The [abstract feature reduction](features.md) permits dictionaries that need not be actual column slacks. Here is a separate construction where **a chosen optimizer supplies every dictionary entry on the tested grid**. It uses all losing columns as well. The construction adds a linearly separated set of prices to [the continuous example](control.md) and uses the integer form of [the sign-cell square completion (3)–(9)](../sign-cell-control/proof.md) at `bd1bd4a02e622d70f1cfa200eddbc886edd15cab`.

## Claim and price regions

Keep all of $W_s$, with the same fixed contrast, global split, $s$ and $\omega$ as in (14). Add the following region $V_s$ in the same ambient box.

* Use the [guarded experiment](extremes.md) on $s$ selectors with $s$ ordinary labels on each side. Use levels $`X_{aj}=1-\delta+\Delta U_{aj}`$ with integer $`0\le U_{aj}\lt L`$ and $\Delta=2\delta/(L-1)$, for $`L=\lceil s^{(3-\omega)/2}\rceil`$. Use the same fixed small wrong payment $e$ on each ordinary edge at $\star$, with $e\lt1-\delta$. Keep all prescribed crossings. Other guard payments can be as in that experiment. Within the later block take half payments.
* Among untested selectors choose one $i_0$ and pay all edges away from a single first left label $v$, splitting all other edges in half. At the other untested selectors use half payments. Fix one edge $e_0$ outside the ordinary block to weight $1+\delta$ and set the other unused weights to one. This marker changes no queried loss. The selector and weight information in (9) and (13) are unchanged. The marker serves only to separate this extra region.

In fact $`g(w)=X_{e_0}-(1+\delta/2)\lambda-C b_{i_0v}`$ is $\delta/2$ throughout $V_s$ at unit scale. It is at most $-\delta/2$ in the uniform part of $W_s$. Elsewhere in $W_s$ the marker selector is central, with $`b_{i_0v}`$ bounded below by a positive constant times $n$ for fixed contrast. Choose $C$ sufficiently large to have $g\le-\delta/2$ there too.

**Author result.** The minimum physical width on the union is $\Theta(D\log D)$. With the same order of cost, the addition can be chosen with a lift of that order and **one common maximizing point per ordinary weight matrix** on $V_s$, independent of all selector choices. Its actual columns give $\mathcal H(\Gamma\mid A)=s^2\ln L$ and zero conditional information given $X$ for each support and each weak order. In particular (15) is sharp to leading order even in this model on $V_s$. The conditional statements here do not require a joint optimizer over an interval of ordinary weights in $W_s$.

## The extra region alone

Take the Minkowski sum over the ordinary edges of the convex hulls of $L$ points per edge with evaluations
```math
        B\Delta \big(2 k U_{aj}-k^2\lambda\big),\qquad
        k=0,\ldots,L-1,\qquad
        U_{aj}=(X_{aj}-(1-\delta)\lambda)/\Delta .
```
All evaluations are linear in price. This costs at most $s^2 L$ inequalities by the simplex lifts. The grid point indexed by $U$ selects that very tuple uniquely. At a column tuple $V$ the deficit is
```math
                   B\Delta\|U-V\|_F^2 .                               \qquad (16)
```
The budget $B$ is fixed below. We specify one common nonnegative factorization for all words and all these column tuples, and then extend to their convex hull. Actual slopes in a given edge coordinate differ by $2B$ per level. With $B\gt1$, two selected tuples cannot collide after addition of word points whose coordinates are zero or one.

Take words with exactly one selector first. Every loss is a sum of payments into its payload on crossing edges. Outside the ordinary edges at the tested selectors these costs have a common $O(D)$-factor description. For the $O(s)$ guard edges and $s$ tested selectors take the individual payments as row functions. On the other edges payments are fixed fractions of the weights depending on the selector but independent of the sampled tuple. A weight feature per edge works, with the coefficient reading the active selector and the cut. For untested selectors this includes the ordinary edges.

Write $Y_i$ for the tested selector indicator, $S_a,T_j$ for the two ordinary label indicators, and $`A_{ia}`$ for membership in the left subset with zero at stars. For an ordinary edge the coefficient of its weight in the ideal repeated loss at selector $i$ is
```math
 H_{iaj}=(1-A_{ia})S_a(1-T_j)+A_{ia}(1-S_a)T_j\space
        =S_a(1-T_j)-A_{ia}S_a+A_{ia}T_j .                            \qquad (17)
```
At a star use instead the payment $`X_{aj}-e`$ to the left and $e$ to the right. The correction to the loss is independent of $X$. First use the **column** weights $`X'_{aj}=1-\delta+\Delta V_{aj}`$ as if correct. The four rows of [the second dictionary](extremes.md) give nonnegative products for this baseline, now with the coefficients on the column side and the selector membership features on the price side. Multiply column entries by $Y_i$ as appropriate. This is a fixed-column representation even when $V$ is wrong. For each feature the maximum over the omitted right label has fixed weak order on the tested queries, including at zero.

It remains to pay for the signed error and the deficit (16). Put $Z=U-V$, $`C_{ij}=Y_i T_j`$ and $u=\sum_i Y_i$. Here $u$ is either zero or one because only the tested selector indicators are included. By (17), after division by $\Delta$ the error is
```math
 \sum_{aj} u S_a(1-T_j) Z_{aj}\space
 -\sum_{ia} A_{ia}Y_i S_a\sum_j Z_{aj}\space
 +\langle AZ,C\rangle_F .                                             \qquad (18)
```
In particular when the unique selector is untested the error is zero, and the following *same* factors pay the entire deficit.

Use $N=2^d$ the smallest power of two at least $s$ and put
```math
                   B=1+sN+N^2 7^d .
```
We detail why the square completion remains exact at $L$ levels.

1. For a reading $D'=a-b$ of $Z$ with $a,b$ integers of absolute value at most $NL$, a row value $x$ and a column value $y$ bounded by $F,G$ in absolute value, use
```math
                     FG(D')^2+xyD' .
```
This has $O(\log(2NL))$ nonnegative products. Mix $(D')^2+\epsilon\eta D'$ with product weights $(F+\epsilon x)(G+\eta y)/4$ over two signs each. For a sign product $c=\pm1$ write the polynomial as $((2a+c-2b)^2-1)/4$. Fold $2a+c$ and $2b$ first by absolute values, then by absolute distances from the center of a common dyadic interval and its successively halved lengths until both are in $[0,2]$. At a fold with centered values $l,r$ the decrease of the expression is $l_+(-r)_++(-l)_+r_+$. Use an initial power of two at least $2NL+1$ after the first fold. All subsequent centers are even, so opposite parity is preserved and the terminal expression vanishes. This also pays a pure square with zero linear part. Each resulting column factor is a nonnegative function of the reading of $V$ times a nonnegative function of the word.
2. Use this identity for the first error of (18) with individual readings and bounds one, paying $`\|Z\|_F^2`$. For the second use the row sums with bounds one, paying $s$ copies of their squares. Complete each padded row-sum reading to the $N$ orthogonal sign readings of the Sylvester matrix and add the other squares with multiplicity $s$. This pays $`sN\|Z\|_F^2`$ using $O(s^2)$ scalar readings.
3. Use the seven-product trilinear identity [in (7) of the square completion](../sign-cell-control/proof.md) on the padded matrices for the last error. Its $7^d$ scalar terms have integer readings of $Z$ with absolute coefficient sums at most $N$, and left and right factors of absolute value at most $N$. Use $F=G=N$. For exactness recall the seven middle forms on quadrants $a,b,c,d'$,
```math
             a+d',\quad a,\quad b-d',\quad c-a,\quad d',\space
             \quad a+b,\quad c+d'.
```
Add the squares of $a-d',b+d',c+a,a-b,c-d',b,c$ with weights $1,1,1,1,1,3,3$. The combined sum of squares is seven times the sum of the four input squares by expansion. At a node with $k$ levels remaining use the extra squares entrywise with weights multiplied by $`7^{k-1}`$ and stop on those terms. Recurse on the seven original blocks only. Thus the scalar squares with the additional pure squares pay exactly $`N^2 7^d\|Z\|_F^2`$ in all, using $O(7^d)$ readings since $`\sum_{j=0}^{d-1}7^j4^{d-1-j}=O(7^d)`$. Every reading still has integer operands bounded by $NL$.

Combining the three terms and restoring $\Delta$ gives exactly (16) plus the error in (18). This is where the integrality of the **levels**, rather than of the fractional payments, enters. For other selector counts use separate column masks. The word loss is a sum of the four nonnegative types in [sign-cell-control (10)](../sign-cell-control/proof.md) with the actual totals, using $O(D)$ factors. Pay (16) separately by the scalar squares. This handles every word. Extend by convex combinations for arbitrary translations and choose one representation per sum, prioritizing the specified tuple columns. The original entries are affine in the translation, which is all this last step uses. The total physical cost is $O(D+s^\omega\log(2sL))$, within counting order. On tested word columns at grid translations each correction factor has at most two weak orders of the maxima over right omissions, one when the scalar depending on $V$ is zero and one when it is positive.

## One table including both regions

Here is the needed rule for separated regions. Let $g(w)=w\cdot v_0$ be at least $\epsilon\gt0$ on one compact price family and at most $-\epsilon$ on the other, with common positive lifts or tables and respective additions $Q_+,Q_-$. Compact bounded closures with the same separation suffice. Take
```math
         Q=\mathrm{conv}\big((Q_++M v_0)\cup(Q_--M v_0)\big).
```
For large $M$ the indicated side wins strictly throughout its own family by boundedness. The lift of $Q$ costs the two added lifts plus two nonnegative weights, using the homogenized hull formulation with weights summing to one. At weight zero any recession projection vanishes since the images are bounded. The diagonal parts of (2) are the original tables.

For a price on either side and a column from the opposite side let $a$ be its unshifted word plus translation, with $`|a_k|\le U`$ and $`|w_k|\le V_0`$. The required loss is
```math
 h_C(w)+h_{Q_{\rm own}}(w)+2M|g(w)|-D U V_0\space
       +\sum_{k=1}^D (U V_0-w_k a_k).
```
Choose $M$ large enough for the first four terms together to be nonnegative. This is a single row function. Use $(V_0-w_k)(U+a_k)/2+(V_0+w_k)(U-a_k)/2$ for each summand. These $O(D)$ products per side handle **all** off-diagonal pairs exactly. With $U$ a strict bound the column coefficients here are strictly positive and, for a fixed coordinate, their weak order over the queries after taking a maximum is independent of the translation, since it adds only a constant. Use zero masks for the other blocks. Extend to all of $Q$ by fixing a convex decomposition per sum as above. The two shifted endpoint sets of word sums can be made disjoint by increasing $M$.

Apply this rule to $V_s,W_s$. The same addition works on the entire union and its selected optimizer on $V_s$ still depends only on $U$. The actual selected column values have at most two weak orders per coordinate on the tested maxima. For the lower estimate (13) take $\Gamma$ to record the optimizer and its fixed column choices, so the addition contributes zero deficit at every price with that label. Thus the matched leading cost in (15) survives the fixed-column restriction here. This transfer uses the marker and does not interpolate the grid construction over an unseparated continuum. It also does not supply a cheap starting pair for the full correlation identity.
