# A sharp comparison when two pairs have positive score

DEPEND · `cr-flat-hierarchy` · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.

In $`G=\mathbb F_2^m`$, let $S$ be the union of $`r\ge2`$ affine planes $`H_1,\ldots,H_r`$ whose joint affine span has dimension $`3r-1`$. For example, give each plane two private coordinates and give its origin an address among $r$ affinely independent addresses on another $`r-1`$ coordinates. Extra coordinates may be zero. In the [same visible list model](diffuse.md) we have the unrestricted implication for a fixed profile

```math
 p(S)\gt5/8+\epsilon\quad\Longrightarrow\quad K=\Omega(n^{(m-2)/2}).
 \qquad (17)
```

This handles two positive pairs with one common difference. No bound is imposed on atom sizes or on the fraction of the error in heavy words. The proof uses the dyadic and half cutoffs and does not require the plane converse.

## Sharpness beyond separate projections

After an affine change of basis, the planes have precisely the coordinate description above. Indeed the $`2r`$ direction vectors of chosen bases and $`r-1`$ differences of origins span dimension $`3r-1`$, hence are independent. In particular every four distinct points of $S$ summing to zero form a designated plane. Address parities force either four points on one plane or two on each of two planes, and the private directions rule out the second case.

Let $p$ be uniform on $S$. As in [the five-point span argument](controls.md#plane-families) at `a03a005457b06b5ea3b14f776de793dd781fb06c` we have $`D_3(p)=3/8`$. A three-dimensional flat contains at most five points of $S$ because six would contain intersecting planes. The span of a designated plane with any one exterior point of $S$ contains exactly five. Averaging these spans uniformly covers $`5/8`$ of $p$ pointwise on $S$. Thus (17) and the [affine count construction](../cr-dyadic/hierarchy.md#affine-controls-and-sharpness) at `aaabbdc977f00eb62b9914c37165222975d143b7` give cost $`\Theta(n^{(m-2)/2})`$ for every fixed $`0\lt\epsilon\lt3/8`$. At $`\epsilon\ge3/8`$ the [checked boundary result](../cr-equality/review.md) at `5194c2325487c7e91bbd3a5c85b8e251bddfebc4` gives a list of smaller order including at equality.

Every proper quotient separately admits a three-flat lift within $`1/(2r)`$ TV. Project first along one nonzero kernel direction. At most one designated plane collapses to a line, since the direction spaces meet only at zero. Extend that line to a plane and replace its uniform law by the uniform law on the extension. This costs half of that summand's mass. All projected summands can now be lifted uniformly to three-flats. Further projection contracts TV.

For example take $`m=5`$, $`r=2`$, $`\epsilon=1/3`$. The profile and the uniform law on a three-flat have identical multisets of cell masses, both are plane mixtures and both pass all separate proper quotient tests at that tolerance. Their costs are respectively $`\Theta(n^{3/2})`$ and $`\Theta(n)`$ if the second flat fixes two coordinate parities. For the second lower bound, condition in every component on the remaining three blocks of signs. Apply the two-block half test to the fixed target parity cell with cap $`4\cdot2^{-5n}`$ on weighted restrictions. The complement has mass at most $`\epsilon`$ while clipped mass in the target cell covers overlap at least $`1-\epsilon`$. The total cost is at most $`4K2^{-2n}B_n^2=O(K/n)`$, so $`1-2\epsilon\gt0`$ forces the stated order. All restrictions in the lower bounds merely account for the same prechosen list.

## A conditional comparison for a fixed nonzero difference

Work with [products and scales](linear.md#allow-every-fixed-finite-number-of-factors) at $`s=3`$. Thus $k$ independent factors with labels added have scale $`D=\prod_j 2^{N_j}/(1+b_j)^{(m-2)/2}`$, where $`N_j`$ is the factor length and $`b_j`$ its shortest block. We need the following numerical bounds for the quotient by $`d\ne0`$. Write $X$ for the full profile there and $Y$ for its wordwise clipped profile at cap $t$.

* The quarter cutoff in the quotient has cost $`O_{m,k}(Dt)`$, with ignored cells allowed. Fix the pivot block in each factor and use the quarter cutoff at $`m-1`$ blocks as in the projection argument in [the dimension step](linear.md#raise-the-dimension). The exponent $`(m-2)/2`$ is unchanged.
* For any affine hyperplane $J$ in the quotient and $`i\in J`$, $`Y_i\le X(J\setminus\{i\})+O_{m,k}(Dt)`$. After fixing pivots, make the [group restriction](six.md#a-scale-closed-under-products-and-cuts) for a basis of the $`m-2`$ directions of $J$. In a factor of remaining length $N$ with shortest block $b$, use $`l=\lfloor b/(m-2)\rfloor`$ groups per basis vector, fixing relative signs in a group and all unused signs. This costs $`2^{N-(m-2)l}B_l^{m-2}\le C_m2^N/(1+b)^{(m-2)/2}`$ for the half cutoff. Multiply across factors, retaining only restrictions whose total labels lie on $J$. Summing over pivot settings restores the original numerator without worsening the shortest length estimate. These uses of the [dyadic bounds](../cr-dyadic/hierarchy.md#capped-tests) are covered by the [independent proof](../cr-thresholds/proof.md) at `da940943257207aec5d2839e593d6920dd0b27ca`.

Partition quotient cells into $P,M,B$ according as their two original labels include two, one, or zero elements of $S$. We claim

```math
 3Y(P)\le X(M)+5X(B)+O_{m,k}(Dt). \qquad (18)
```

With no positive pair this holds immediately. With one use the quarter cutoff, giving the stronger coefficient one on $B$. If there is more than one pair in $P$, their four points sum to zero. They must be one designated plane. There are then exactly two positive pairs, since no four-point equation mixes different planes. Denote the two quotient cells by $i,j$.

There is an affine hyperplane in the quotient containing $i$, avoiding $j$ and avoiding every member of $M$. In the original space prescribe value one on the pair $i$, zero on the pair $j$, and zero on all the other designated planes. This is affine within each plane. It extends to an affine functional by independence of the indicated bases and origin differences, and is constant along $d$, so descends. Interchange $i,j$ for the second hyperplane. The two restricted half comparisons give

```math
 Y(P)\le2X(B)+O_{m,k}(Dt).
```

The quarter tests at $i$ ignoring $j$ and at $j$ ignoring $i$ also give $`Y(P)\le X(M)+X(B)+O_{m,k}(Dt)`$. Add this last inequality to twice the preceding one to prove (18). In particular the argument tolerates arbitrary concentrations in the mixed pairs. The condition actually used here is existence of these two separating hyperplanes whenever there are two positive pairs.

## Multiplication, clipping and the exact error

For the original product let $F,A$ be full and clipped profiles at cap $t$, and write

```math
 a=A(S),\qquad u=F(S)-a,\qquad b=F(G\setminus S)=1-a-u,
 \qquad s_0=\sum_i F_i^2 .
```

Take $L$ to be the supremum of limiting $`(a-5/8)_+`$ at $`Dt\to0`$ over every fixed finite factor count, as in [the supremum convention](linear.md#allow-every-fixed-finite-number-of-factors). The product bound $`a\le5/8+L+o(1)`$ holds uniformly at each fixed count. Pair words by disagreement masks. At each mask of nonzero difference the product of the two weights has twice as many factors by cancellation across cuts. Apply (18) at cap $`t^2`$ before normalization. Summing gives, for ordered pairs,

```math
 3\sum_{i,j\in S,\ i\ne j} A_i A_j
 \le 2(a+u)b+5\sum_{i,j\notin S,\ i\ne j} F_i F_j +o(1).
```

Indeed the two endpoint caps give a lower bound on the product clipped at $`t^2`$, and the full mixed products count both orientations. The cost vanishes by [bound (15)](linear.md#allow-every-fixed-finite-number-of-factors). For zero difference use the bound defining $L$ at twice the factor count on the normalized product. Again (15) absorbs its uniform remainder. This gives

```math
 8\sum_{i\in S} A_i^2\le 5s_0+8Ls_0+o(1).
```

Subtract five times the clipped diagonal inside $S$ and add the off-diagonal comparison. With $`\delta_S=\sum_{i\in S}(F_i^2-A_i^2)`$ we obtain

```math
 3a^2\le 2(a+u)b+5b^2+5\delta_S+8Ls_0+o(1).
```

The eighth cutoff gives $`8A_i+(F_i-A_i)\le1+o(1)`$. Hence $`\delta_S\le u/4+3u^2/4+o(1)`$ by multiplying $`2A_i+(F_i-A_i)\le1/4+3(F_i-A_i)/4+o(1)`$ by the excesses in $S$. The crucial cancellation is

```math
 3a^2-2(a+u)b-5b^2-5(u/4+3u^2/4)
 =8a-5+\frac{u}{4}(27b+3a).
```

Thus $`a-5/8\le Ls_0+o(1)`$. At every limit with positive violation, total clipping loss is less than $`3/8`$ since $`a\gt5/8`$. The eighth cutoff forces $`s_0\le\max F_i\le1/8+(7/8)(3/8)\lt1/2`$. Taking suprema gives $`L=0`$.

Finally take cap $`2^{m-mn}`$ on the actual weighted components and divide it by each positive mixing probability on normalization. The weighted mean of $`Dt`$ is at most $`2^m K/(1+n)^{(m-2)/2}`$. If a subsequence had smaller order than (17), this mean would vanish. The sum of clipped masses on $S$ is then at most $`5/8+o(1)`$ by the uniform estimate at $`k=1`$ and discarding the vanishing weight with parameter above the square root of the mean. It dominates the actual word overlap on $S$, at least $`p(S)-\epsilon`$. This proves (17).

## Replay

Run `python3 -B -W error pairs.py` here. The [finite checks](pairs.py) cover $`2\le r\le19`$, constructing both separating hyperplanes for each of 567 two-pair directions, and the five-point mixtures. They verify the projection error on all 31 single-direction quotients of the five-bit example. [TwoPairs.lean](TwoPairs.lean) proves the scalar combination, the clipping calculation after passage to a limit, and the final numerical contraction. The incidence arguments, quadratic restrictions, mask sums, limiting argument and list transfer are hand proofs. The product convention, projection costs and count estimates used here are in [the dimension argument](linear.md) at `7a033418bea28cc4a434c747ff2d822e7412fe94`.
