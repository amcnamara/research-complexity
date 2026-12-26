# A weighted converse for four parity blocks

DEPEND · `cr-weighted-hull` · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.

**Claim.** In the four-block model of [the weighted test](../cr-flat-hierarchy/weighted.md) at `f0ce0099565280a6b4a324c84df3924dd70f8dda`, define the following score on $`G=\mathbb F_2^4`$. Number the bits from the low end of a binary integer.

| Set | Cells | Score $U$ |
|---|---|---|
| $`\{0\}`$ | 0 | 8 |
| $B$ | 4, 8, 12 | 0 |
| $C$ | 3, 7, 11, 15 | 4 |
| $J$ | The other eight | 2 |

The score is eight times the unit-range test in that note. Its largest average on an affine three-dimensional flat is three. Indeed if $`\chi_i`$ are the sign characters, set $`\sigma_1=\sigma_2=-1`$ and all other nonzero signs to one. Then $`U=(5+g)/2`$ where $`g=\sum_{i\ne0}\sigma_i\chi_i`$. A hyperplane has just one nonzero nonconstant character expectation, equal to a sign.

Let $P$ be uniform inside each parity cell with profile $p$. A single prechosen list has $K$ normalized exponentials of real quadratics on the $`4n`$ visible signs, including limits, with arbitrary fixed probabilities. Each label may redesign all fields and all interactions, also between blocks. There are no auxiliary signs, observations or unpriced choices. If the list law $Q$ has whole-word TV at most $`\epsilon`$, then along any subsequence with $`K=o(n)`$,

```math
 \limsup_n U\cdot p \le 3+\frac{23}{2}\epsilon. \qquad (1)
```

Thus a fixed profile strictly violating this inequality requires $`K=\Omega(n)`$. All invertible affine relabelings of this score work as well. Relabeling the tests uses arbitrary directions and affine hyperplanes in the proof. It requires no change to the sampler.

For the assigned $`p=(1+g/13)/16`$, $`U\cdot p=3+1/13`$. At $`\epsilon=1/156`$ the gap above (1) is $`1/312`$. The profile is a plane mixture, hence [the count construction](../cr-dyadic/hierarchy.md#affine-controls-and-sharpness) at `aaabbdc977f00eb62b9914c37165222975d143b7` gives $`O(n)`$. The least length is therefore $`\Theta(n)`$. The argument below gives a sufficient criterion for a class of weighted scores. It does not need the exact hull converse for arbitrary scores.

## A sufficient criterion using different comparisons in different directions

We state the criterion on four bits. Use any score $`0\le U\le M`$ and let $b$ be its largest three-flat average. For each nonzero $d$, group cells into pairs $`i,j=i+d`$. Choose symmetric nonnegative coefficients $`\theta_{ij}`$ such that the following test holds on the three-bit quotient, whose coordinates $h$ represent pairs $`\{i,j\}`$. Write $X,Y$ for the full and wordwise clipped profiles on that quotient. We require

```math
 \sum_{h=\{i,j\}}\big[\theta_{ij}Y_h+(U_i+U_j-2b-\theta_{ij})X_h\big]\le o(1).
 \qquad (2)
```

The limit here is at vanishing cap parameter for every fixed finite product count, specified below. Either orientation represents the same coordinate. A nonnegative combination of known comparisons is allowed.

For a probability vector $F$, $`0\le A\le F`$, write $`E=F-A`$, $`e=\sum_i E_i`$ and

```math
 \begin{aligned}
 s_0&=\sum_i F_i^2,\qquad \delta_0=\sum_i(F_i^2-A_i^2),\\[0pt]
 H_i&=U_i A_i+\sum_{j\ne i}(\theta_{ij}-U_i)F_j.
 \end{aligned}
```

Choose $`c\ge0`$. It suffices that for every such pair of vectors satisfying $`8A_i+E_i\le1`$ for all $i$ and $`U\cdot A\gt b+c e`$, we have

```math
 s_0\le\eta\lt1,\qquad \sum_i E_i H_i\le c(e-\delta_0)
 \qquad (3)
```

for a fixed $`\eta`$. Then every short list as above satisfies $`\limsup U\cdot p\le b+(M+c)\epsilon`$. In particular the test works on arbitrary profiles, without assuming they share the symmetries of the score.

### Inputs and quantifiers

Use [the fixed-product argument](../cr-flat-hierarchy/linear.md#allow-every-fixed-finite-number-of-factors) at `7a033418bea28cc4a434c747ff2d822e7412fe94`. In the proof only, $f$ is a product of $k$ independent normalized quadratic exponentials on disjoint sites. Add their parity labels. A factor $j$ has $`N_j`$ signs and shortest block length $`l_j`$, possibly zero. In four bits with three-flat tests and in three bits with plane tests the scale is the same function

```math
 D=\prod_{j=1}^k \frac{2^{N_j}}{1+l_j}.
```

Write $F$ for the full profile of $f$, $A$ for the profile of $`\min(f,t)`$ at a positive word cap $t$. In this proof $`o(1)`$ is uniform as $`Dt\to0`$ at each fixed $k$. Use the following inputs.

* The [dyadic cutoffs and product rule](../cr-dyadic/hierarchy.md#capped-tests), independently checked in [the threshold proof](../cr-thresholds/proof.md) at `da940943257207aec5d2839e593d6920dd0b27ca`, give $`8A_i+E_i\le1+o(1)`$ on four bits. In particular $`\delta_0=\sum_i E_i(2A_i+E_i)\le e/4+3e^2/4+o(1)`$. They give $`3Y_h\le\sum_{u\ne h} X_u+o(1)`$ on three bits. For unequal lengths fix the surplus signs in each factor and sum over their settings. The central binomial bound gives the displayed scale as in [the product proof](../cr-flat-hierarchy/linear.md#allow-every-fixed-finite-number-of-factors).
* Inside any affine plane $L$ on three bits, $`Y_h\le\sum_{u\in L\setminus\{h\}}X_u+o(1)`$ for $`h\in L`$. This is the [oblique half restriction](../cr-flat-hierarchy/six.md#a-scale-closed-under-products-and-cuts) at `031ccd1f9bb6fcdb44410e3a69e11e4fa42eed96`. In each factor use $`\lfloor l_j/2\rfloor`$ groups per basis direction, one sign from each contributing block in a group. Fix relative signs in each group and all unused signs. The restriction stays quadratic, with one free sign per group. Sum the two-block half test on restrictions landing in $L$. Its cost per factor is $`2^{N_j-2r}\binom r{\lfloor r/2\rfloor}^2=O(2^{N_j}/(1+l_j))`$ for $`r=\lfloor l_j/2\rfloor`$.
* For every nonnegative score on three bits with all plane averages at most $a$, its score on $Y$ is at most $`a+o(1)`$ for normalized products. This uses [the plane case for all fixed counts](../cr-flat-hierarchy/linear.md#base-case-for-products-at-the-plane-scale) at `7a033418bea28cc4a434c747ff2d822e7412fe94`. That candidate uses the multiplication algebra of [the plane converse](../cr-affine-converse/planes.md) at `1462f6e2146ad1230b9eaa1e7ff5383674aeb706`. We state the dependence separately from verification.

Projection from four bits along $`d\ne0`$ preserves these asymptotic bounds. Choose a pivot bit where $d$ is one. Fix all signs in its block in each factor. Adding $d$ times the pivot parity and deleting the pivot gives a translation of the remaining label. Normalize each positive-mass restriction and divide the cap by its mass. If there are $r$ fixed signs altogether, the new scale is at most $`2^{-r}D`$ and there are $`2^r`$ settings. The mean cap parameter is at most $`Dt`$. Thus bounded errors uniform at vanishing parameter average to $`o(1)`$, by discarding weights with parameter above the square root of the mean. Translations act on the tests as well. The clipped masses sum exactly over the word restrictions.

### Proof of the criterion

For any mask $T$ of signs let $`x^T`$ flip those signs, $`W_T(x)=f(x)f(x^T)`$, $`Z_T=\sum_x W_T(x)`$, and let $d$ be the parity difference of the endpoints. Every ordered pair occurs once. The weights $`Z_T`$ sum to one. Normalize positive-mass products at cap $`t^2/Z_T`$. There are $`2k`$ factors because all terms crossing the cuts cancel in the sum of the two energies, the duplication identity of [Chayes, Machta and Redner, (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7). For the split scales $`D_T`$, [the cut estimate (15)](../cr-flat-hierarchy/linear.md#allow-every-fixed-finite-number-of-factors) gives

```math
 \sum_{T:Z_T\gt0} Z_T D_T t^2/Z_T \le C_k(Dt)^2 .
```

Indeed under a uniform cut, except with probability exponentially small in the shortest length, both new shortest lengths in a factor are at least a quarter of the old one. Averaging the reciprocal denominators, counting all masks and multiplying across factors yields the bound. Thus the uniform errors below average to $`o(1)`$.

For $`d\ne0`$, apply (2) after projection, and count each unordered cell pair once. For the full masses, both orientations are equal under the flip. For the clipped masses the product of clipped endpoints is at most the product clipped at $`t^2`$. Summing over all masks of each difference and dividing by two gives

```math
 \sum_{\{i,j\},\,i\ne j}
 \big[(U_i+U_j-2b)F_iF_j-\theta_{ij}(F_iF_j-A_iA_j)\big]\le o(1). \qquad (4)
```

Let $L$ be the supremum of the positive part of $`U\cdot A-b-c e`$ over limit points as $`Dt\to0`$, taking the union over all fixed finite counts. It is bounded. Compactness in the profile coordinates gives $`U\cdot A-b\le c e+L+o(1)`$ at each fixed count. For zero difference use this same estimate at $`2k`$. The total normalized weight on those masks is $`s_0`$ and their weighted clipping loss is at most $`\delta_0`$, again by the product of clipped endpoints. Hence

```math
 \sum_i (U_i A_i^2-bF_i^2)\le c\delta_0+Ls_0+o(1). \qquad (5)
```

Expand $`(U\cdot F-b)\sum_i F_i-U\cdot E`$ and subtract the left sides of (4) and (5). The remainder equals

```math
 \sum_i U_i E_i(F_i+A_i-1)
 +\sum_{\{i,j\},\,i\ne j}\theta_{ij}(F_iF_j-A_iA_j)
 = \sum_i E_i H_i-\sum_{\{i,j\},\,i\ne j}\theta_{ij}E_iE_j .
```

At a limiting positive violation, (3) thus yields $`U\cdot A-b-c e\le Ls_0\le L\eta`$. Taking the supremum gives $`L=0`$.

For an actual list take cap $`16\cdot2^{-4n}`$ on weighted components. After dividing each cap by the corresponding positive mixing probability, the mean parameter is at most $`16K/(n+1)`$. The sum of the weighted clipping losses is bounded by the mass of $Q$ above that common cap, measured by the sum of positive excesses. This is at most the whole-word TV because the cap bounds every target atom. The summed clipped profiles dominate the profile of $`\min(P,Q)`$ pointwise. Its deficit from $p$ has total mass at most $`\epsilon`$. Since $`0\le U\le M`$, the same overlap gives

```math
 U\cdot p\le b+(M+c)\epsilon+o(1).
```

These uses of $`\epsilon`$ are linked by the one global error. The term $`c\epsilon`$ is a loss in the component estimate. No additional error is allowed for a cell or mask. Finite inequality arguments extend to component limits by approximation on each finite word space.

## The three types of difference

Set $`M=8`$, $`b=3`$ and $`c=7/2`$. The four-point linear space $`B\cup\{0\}`$ has three other cosets, $C$ and the two halves of $J$ distinguished by their low two bits. Use these symmetric coefficients in (2).

| Difference $d$ | Pairs receiving nonzero $`\theta`$ | Value |
|---|---|---|
| $`d\in C`$ | $`0,C`$ | 6 |
| $`d\in J`$ | $`0,J`$ | 4 |
| $`d\in B`$ | $`0,B`$ or $`C,C`$ | 8 |
| $`d\in B`$ | $`J,J`$ | 4 |

All other coefficients vanish.

**Differences in $C$.** The pair containing zero has excess $`U_i+U_j-6=6`$. The other seven pairs have excess $`-2`$. Thus (2) is twice the quarter test with that pair as the selected quotient cell.

**Differences in $J$.** The pair containing zero has excess four. The three pairs meeting $B$ have excess $`-4`$, and the rest have zero excess. The four relevant pairs in the quotient are exactly the image of $`B\cup\{0\}`$, a plane since $d$ is outside it. This gives (2) by the half restriction.

**Differences in $B$.** There are three positive pairs, one through zero and two in $C$. Use the score $`U_i+U_j`$ on every quotient cell, so $`\theta_{ij}=U_i+U_j`$ throughout this difference. Each plane in the quotient lifts to a three-flat, hence this score has plane averages at most six. The nonnegative plane bound gives (2). This step charges the full mass of the product. It does not assert the stronger signed comparison with only the positive pairs clipped.

## Paying for clipping

Suppose at a limit that $`U\cdot A\gt3+(7/2)e`$. From the eighth cutoff $`A_i\le1/8`$ and the score table,

```math
 3+(7/2)e\lt U\cdot A
 =2(1-e)+6A_0+2A(C)-2A(B)\le15/4-2e .
```

Hence $`e\lt3/22`$ and $`s_0\le\max_i F_i\le(1+7e)/8\lt1/4`$. Write $`x=F_0`$ and $`y=F(C)`$. We verify $`H_i\le2`$.

* At zero all other coefficients are at most eight, so $`H_0\le8A_0\le1`$.
* On $B$, $`H_i=8x\le1+7e\lt2`$.
* On $J$, $`U_i=2`$ and all incident coefficients are at most four. Hence $`H_i\le2A_i+2(1-F_i)\le2`$.
* On $C$, the edge to zero has coefficient six, other $C$ edges have eight and all remaining edges have zero. Therefore

```math
 \begin{aligned}
 H_i&=4A_i+2x+4(y-F_i)-4(1-x-y)\\[0pt]
 &\le 6x+8y-4\le3/4+8e\lt2.
 \end{aligned}
```

The last bound uses $`x=A_0+E_0`$, $`y=A(C)+E(C)`$ and $`E_0+E(C)\le e`$. Now

```math
 c(e-\delta_0)\ge (21/8)(1-e)e\ge2e\ge \sum_i E_i H_i .
```

This verifies (3) and proves (1). In particular the loss allowed for the simultaneous positive pairs is bounded without any extra assumption on the mass of heavy words.
