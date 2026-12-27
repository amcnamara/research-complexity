# Nearly maximal price when the number of ownership changes is small

SYNTH · online · [Arbitrary fragmentation](scatter.md) · [Stack test](frames.md)

A split of an $M$-bit word colors each position by its owner. Count a **switch** at an adjacent pair with different colors. Use the genuine circuit predicate, $`M=2^m`$, $s=m^2$, $`L=s\log_2 s`$ and the joint fractional price of [equation (1)](scatter.md#decision). Let $`q=q(m)=o(L)`$. Uniformly over nonempty menus of exact halves with at most $q$ switches each, the price is

```math
(1/2+o(1))L . \qquad (14)
```

This includes sets of scattered pieces well beyond one interval. A **single fixed cube** of $`U\sim L`$ independent positions suffices for each switch budget. At $`2U+1`$ switches every such cube admits an evasion. Include all its free positions on one side and fill that side to exactly half with the earliest available other positions. A prefix with at most $U$ insertions has at most $`2U+1`$ switches. Fix the opposite side and pool all compatible NO words. This is a limit of one fixed cube. [Randomizing the cube](scatter.md) still proves a superlinear price even without a switch budget.

## Why reorder the free positions?

The [earlier layout](../tape-synth-adaptive/halves.md#a-common-placement) at `9342ef8c25173ac93811a923494710f60b69a020` pairs opposite positions inside each block. Disjoint intervals can collect both members of many pairs. Here we order the positions so that a long constant stretch of ownership touches many different logical blocks. The order must have a cheap decoder in the YES circuit. A freely stored permutation of all positions would leave this unproved.

Use the **original** parameters of [the fixed-split dictionary, (6)–(7)](../tape-synth-cover/reject.md#paying-for-the-dictionary-and-all-remaining-bits) at `4edf9918ee77be0b0288ed0419c700c711a0c77c`. In particular $`h=\lfloor\log_2 s\rfloor`$, $`\ell=\lceil\log_2(h+1)\rceil`$, $`B=2\lceil(h+6\lceil\sqrt{h\ell}\rceil)/2\rceil`$, $`d=h-30\ell`$, $`R=2^{h-3\ell}`$ and $`G=\lceil s(h+\ell)/(RB)\rceil`$. Take $`N=RG`$ blocks of $B$ bits, $`U=NB`$ and $`T=\lceil40s\ell/(6\lceil\sqrt{h\ell}\rceil)\rceil`$. Thus $`R=\Theta(s/h^3)`$, $`G=\Theta(h^3)`$, $`B\sim h`$, $`U\sim L`$ and $`T=o(N)`$. For the new layout take

```math
p=\left\lfloor\min\{h,U/(q+1)\}^{1/4}\right\rfloor,\qquad D=p^2 .
```

Then $`p\to\infty`$, $`D=o(B)`$ and $`qD=o(U)`$.

## Two small lists of permutations

On a set of size $n$ there are $p$ permutations $`\pi_i`$ such that for all subsets $X,Y$,

```math
\left|\frac{1}{np}\sum_{i=1}^p|\{x\in X:\pi_i(x)\in Y\}|
-\frac{|X||Y|}{n^2}\right|\le\frac3{\sqrt p}. \qquad (15)
```

Here and below take $p$ sufficiently large. For one uniform permutation let $V$ count these incidences and put $`a=|X|`$, $`b=|Y|/n`$. For $`0\le\lambda\le1`$, expand the product for $`\exp(\lambda V)`$ in the indicators of membership in $Y$. A specified set of $j$ incidences has probability at most $`b^j`$ by sampling without replacement. Hence

```math
\mathbb E\exp(\lambda V)\le(1+b(e^\lambda-1))^a
\le \exp(ab\lambda+n\lambda^2).
```

We used $`e^\lambda-1\le\lambda+\lambda^2`$ on this interval. For $p$ independent permutations, apply Markov at $`\lambda=3/(2\sqrt p)`$ to a positive excess of $`3n\sqrt p`$ over the expected total. The failure probability is at most $`e^{-9n/4}`$. Union over at most $`4^n`$ ordered pairs suffices. A negative excess is a positive one for the complementary target. Compare [Bardenet and Maillard, Lemma 1.1](https://arxiv.org/pdf/1309.4029#page=2) for the general sampling comparison.

Choose such a list on $R$ rows and independently a suitable list $`\rho_j`$ on $G$ block indices. Use the $D$ maps

```math
(r,g)\longmapsto(\pi_i(r),\rho_j(g)),\qquad 1\le i,j\le p .
```

The analogous error on all subsets of the $N$ blocks is at most $`6/\sqrt p`$. Indeed take uniform $`r,g,i,j`$. Test membership of $`(r,g)`$ in a source set and of its image in a target set. Conditional on $`g,j`$ replace $`\pi_i(r)`$ by an independent uniform row in the target. The probability of the joint test changes by at most $`3/\sqrt p`$ by (15) on the two row sections. Then fix the old and new rows and do the same on the two column sections. The final probability is the product of the two densities.

## Placement and balance

Use physical addresses $`\lfloor Ml/U\rfloor`$ for $`0\le l\lt U`$. Partition the logical offsets inside every block into successive groups of length $D$ with a possible final remainder. For each full group number, visit all $N$ source pairs $`(r,g)`$ in lexicographic order. Give that source $D$ consecutive active positions, indexed by $`(i,j)`$. The bit at such a position belongs to block $`(\pi_i(r),\rho_j(g))`$ at the group's offset numbered by $`(i,j)`$ in lexicographic order. Each map is a permutation, so for each logical offset every block occurs exactly once. Append the remaining offsets in ordinary block order. Set unused physical positions to zero.

Fix a half-size owner set with at most $q$ switches. For block $y$ let $`b_y`$ be its number of positions of that color and put $`V=\sum_y b_y`$. Every interval $`[u,v)`$ contains $`\lceil vU/M\rceil-\lceil uU/M\rceil`$ active addresses, so $`|V-U/2|\le q+1`$. In the sequence restricted to the active addresses there are at most $q$ switches. At most $q$ of the disjoint groups of $D$ consecutive active positions belonging to individual sources have both colors.

Test any set of target blocks $Y$ of relative size $`\beta=|Y|/N`$. For each full group number, give all $D$ positions of each source the first color seen there. The two-list estimate with $X$ the set of sources of the selected color bounds the absolute discrepancy between its count in $Y$ and $`\beta`$ times its total by $`6ND/\sqrt p`$. Changing a position back changes this discrepancy by at most one, since the coefficient is $`{\bf1}_Y-\beta`$. The leftover offsets affect fewer than $ND$ positions. Summing, then replacing $V$ by $U/2$, gives

```math
\left|\sum_{y\in Y}(b_y-B/2)\right|
\le 6U/\sqrt p+qD+ND+q+1=o(U). \qquad (16)
```

Apply (16) separately to blocks above and below half. Thus $`\sum_y\min(b_y,B-b_y)=U/2-o(U)`$ simultaneously on all allowed splits.

## Exact gate budget

On an $m$-bit address $x$, compute $`l=\lceil xU/M\rceil`$. Check $`l\lt U`$ and $`\lfloor Ml/U\rfloor=x`$. These are necessary and sufficient because $`M\gt U`$. The multiplication by an $`O(h)`$-bit constant uses $`O(h)`$ shifted additions with $`O(m)`$ gates each. For the reverse check compare $`xU\le Ml\lt xU+U`$. Division by $M$ for the ceiling needs only wires, a low-bit nonzero test and an increment. The full address test therefore costs $`O(mh)`$ gates.

The group number and indices are obtained by quotient and remainder by fixed positive integers on $`O(h)`$ bits. Use bitwise long division with compare and conditional subtract per step for $`O(h^2)`$ gates per division. Skip the leftover branch when there are no leftover offsets. In a full group decode the permutation images by unary equality tests on all choices of $`(i,r)`$ and $`(j,g)`$, followed by ORs for the output bits specified by the two fixed lists. This takes $`O(ph(R+G))`$ gates. The remaining indexing, offset and branch operations take $`O(h^2)`$. All arithmetic uses ordinary bounded fan-in Boolean gates, including carries. The validity bit masks the final output.

The extra cost over [the dictionary and packing](../tape-synth-cover/reject.md#paying-for-the-dictionary-and-all-remaining-bits) is at most

```math
O(mh+h^2+ph(R+G))=O(s/h^{7/4})=o(s\ell/h).
```

The parent leaves $`9s\ell/d-O(s/h^2)`$ gates after compiling every payload with at least $T$ hits. Consequently that condition still suffices for YES. In [the rectangle inequality (9)](scatter.md#bounding-one-outcome-under-the-common-law), now with the original parameters, $`N(B-d+3+2\log_2(B+1))+TB=o(U)`$. By (16), every allowed safe product has mass at most $`2^{-U/2+o(U)}`$ in this same cube. The circuit count still gives a NO fraction tending to one. Condition on NO and average as before, obtaining (14) since the sparse upper bound uses just one split.

## Implication for the tape test

If one frame has $`J=o(L)`$ junctions available, all its **exactly balanced** partitions belong to (14). More generally among $f$ selected split frames, [the nested count (11)](frames.md#a-joint-bound-on-switches) allows at most $`(J-1)/q`$ frames with more than $q$ switches, for $`q\ge1`$. At each fixed length the remaining balanced labels form a menu for (14) when $`q=o(L)`$. The source may depend on that budget. This is a statement about the entire set of possible NO words for one submission. Applying the lower estimate to words in a particular record, or multiplying it over different frames, requires hypotheses on the actual retained inputs. No tape-time conclusion is made.
