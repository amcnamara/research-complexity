# From the two generators to a uniform bound

Use the [parent statement](../bit-linear-exponent/evidence.md#exact-claim), [partition](../bit-linear-exponent/rank.md) and [completion argument](../bit-linear-exponent/transfer.md#no-early-accepting-hit) at `c94d1d29d58a161ce69153e3285e8b2dbebc9902`. Their own [completion inputs](../bit-fixed-arity-names/completion.md) are at `62cb4d100fced7d15f63f8a51d2d73ed7563e3a0`. We use the new [record parameters](records.md#scales) and the three [short layers](short.md#enumeration). The estimates below check which properties of the printer are needed to reuse those arguments.

## Slopes and affine predicates

Fix a promised core, an admissible marking and a term. Designate all listed errors certified by that term outside its [name exceptions](packing.md). Fix the shared seed and the first layer of short data. These determine which slots use anchors and which lines to use, except for their slopes. At every raw slope choice the free truth bits and indices of the third layer are coordinates of the inner cube. The maps from slot indices to low name words are affine. They have disjoint blocks of index bits, including within a record. The first three successor tables vanish.

Put

```math
\begin{aligned}
 l_0&=\lceil\log_2(16M)\rceil,\qquad
 L=l_0\ (w=1),\qquad L=2^w l_0\ (w\ge2),\qquad B=wL,\\[0pt]
 R&=\lfloor g/2\rfloor,\qquad
 K=8\tau(a(1+2^{w+1}w)+2),\qquad Z=\lfloor B/(R-w+1)\rfloor,\qquad C=Z+2K .
\end{aligned}
```

Eventually $`R-w+1\ge g/4`$, and $`Z\le8\tau w2^w(a+4)`$. The entire slope data of any $`C`$ records use at most $`3gC\le E_0\ell/2`$ bits, directly from these inequalities and $`g\tau\le\ell`$. Under the second layer any prescribed values on that many slope bits have probability at most twice the exact uniform probability by the parity estimate. Under independent uniform slopes a nonzero mask on a record's three low name words vanishes on the linear maps with probability at most $`\pi=c_{d,h}/z`$ for a constant independent of all fixed choices. Indeed take a slot with nonzero mask and use the [line estimate](records.md#a-line-through-any-main-name).

Apply the parent partition, exposing the three raw slopes when a record is revealed. Keep previously split arguments in the span on hidden low name bits and include the next proposed predicate. The larger domain leaves hidden low names arbitrary and uses the actual maps on revealed records. Equations retain their printed-bit meanings. When the space supported on a set of $`i\le K`$ hidden records has dimension above $Ri$, reveal that set and restart. By projection the retained dimension drops by at least $`Ri+1-w\ge(R-w+1)i`$. It increases by at most $w$ per split. The total number of these revealed records is at most $Z$.

With no such set, reveal the full support of a nonzero disappearing mask of size below $K$ if there is one. Stop exceptionally when the accumulated number of these exposures reaches $K$. If there is a loss but no such small one, charge a terminal loss on $K$ records. At most $C$ records are charged in any history. With no loss the restricted and unrestricted linear images agree, since they have the same annihilator. Their affine translates agree too since every hidden translation lies in the unrestricted image. The parent can therefore exclude a failing tuple in the actual region, then split on its first disagreement with at most $w$ children. Either all affine predicates already hold on the larger region or this split removes at least a $`2^{-w}`$ fraction of the actual uniform mass whenever the region has a possible hit.

For clarity the upper bound on the fraction of raw slope seeds with an exceptional path is

```math
2(L+1)w^L(C+2)\big(3(L+1)(1+KB)^K\big)^{C+1}
 \left((2^R\pi)^K+2^B\pi^K\right).
```

Use [the transcript count](../bit-linear-exponent/rank.md#adaptive-counting). Small supports are specified by ranks within the at most $KB$ records in a basis of small vectors. A support of size $i$ admits at most $`2^{Ri}`$ masks. A terminal large loss can be charged over all $`2^B`$ masks. For each fixed transcript and concrete extensions by exposed slope values, ignore silent tests of hidden records. The resulting upper bound uses only assignments on at most $C$ records. Charge the factor two for the **whole assignment** and sum its independent weights as in the parent. This argument does not assume that the actual slopes are independent after adaptive tests. The expression is $`o(1/M)`$ because $`2^R\pi\le m^{-1/(3\tau)}`$ eventually, $`w^L2^B=O_w(m^{a2^w(\log_2 w+w)})`$, and the other factors outside the powers are polylogarithmic at fixed parameters.

At depth $L$ the remaining uniform mass is at most $`(1-2^{-w})^L\le1/(16M)`$. For every fixed choice before the third layer the absolute error on the at most $`w^L`$ resulting affine regions is in total at most $`w^L\beta\le1/(16M)`$. The translation in free truth bits is fixed at this stage. The only issue left for this bound on designated hits is early acceptance in the larger domain.

## Why an early acceptance is impossible

Suppose a designated hit $Y$ lies in such a region with at most $B$ equations and at most $C$ revealed records. Its [stripped prohibitions](packing.md) have weight at most $`z^{H_h}`$ and disagree with $Y$ at every literal. There are at most $n$ certificate pins. The following checks justify the use of the parent count.

* In decreasing size, replace extensions of any nonempty proper center of link weight above $`z^{-2}`$ by that center. The mass reaching the next size or smaller is at most $`z^{H_r}(1+z^2)\le z^{H_{r-1}}`$. Disagreement persists. Remove supersets.
* Reserve $`H'`$, positions of pins and reveals, and positions with incident record or label weight above $`z^{-H_1-4}`$. Close under the six names. After substitution, also reserve and close on the support of any equation combination with nonzero remaining name part on at most $B$ records. Rank drops at each such step. The [closure bound](records.md#decisions-at-each-slot) gives at most
  $`p'+(n+C+B^2+O_h(z^{2H_1+4}))\sum_{i=0}^D6^i=O(n)`$
  positions, since $`p'=o(n)`$, $`z^{4(H_1+10)}\le n`$ and $D$ is fixed. Copy both records there. This preserves all required zero tables, including those on the enlarged special set.
* Apply the [pivot selection](../bit-fixed-arity-names/completion.md#keeping-both-choices-of-a-pivot-legal) using truth columns first and then distinct name records. Every functional witnessing a further name dimension sees more than $B$ remaining records. On the $`u=m-O(n)`$ nonreserved nonpivot positions, called $U$, all labels exclude $m$. For each name pivot there are more than $m/2$ permitted low words in $U$ before pairing under its bit flip. Indeed at most $`m z^{-H_1-4}+O_h(1+(1+B)^h m z^{-2})`$ additional names are excluded by unary restrictions, same-record distinctness and extensions of earlier offers. Thus both offered choices are legal for every combination.
* The [remaining restrictions on U](../bit-fixed-arity-names/completion.md#conditions-on-the-free-block) have the parent's bounds with the new scales. Internal weight is $`O_h(z^{H_1})`$, row and label maxima $`O_h(z^{-H_1-4})`$, and proper link maximum $`O_h(z^{-2})`$. Remainders from pivot offers have mass and proper links $`O_h((1+B)^h z^{-2})=O(z^{-1})`$. Squared sums of row and label weights are bounded by maximum times sum in each family, and twice the sum of those bounds together. We have $`z^{H_1}=o(\sqrt u)`$ and $`z^{-1}=O(u^{-1/\tau})`$. The [finite expansion](../bit-fixed-arity-names/expansion.md) and [unique-loop count](../bit-fixed-arity-names/guards.md) thus apply, even though the fixed expansion depth required can be very large.
* The copied positions force zero on their own. The free part does so by the unique-loop count, and pivots read only the free part. Toggle the basis columns to solve the equations, consistent by $Y$. This yields distinct products for distinct free completions. They are in the full certificate slice and preserve pins, all name relations and the accepting affine predicates. The positive implication puts all of them in the error set. It is immaterial whether these new products belong to the list.

With $`F_j=1+2j+8(j)_2+128(j)_3`$ for falling factorials, the resulting count is at least
```math
F_u^{2u}\exp(-O(1+z^{H_1}+\log u))\ge F_m^{2m}2^{-O(n\log m)}.
```

The [source upper count](../bit-dense-control/density.md#counting-the-first-and-second-steps) at `fe6549f287ad62933f6d20f74ed0894ca33f11bf` implies promised fraction at least $`2^{-\gamma m-O(n\log m)}`$. This exceeds the error budget since $`n\log m=o(m^\epsilon)`$. Hence early acceptance has no designated hit.

The three charges for exceptional slopes, final uniform mass and inner bias cost at most $`3/(16M)`$ after averaging. Add the name exception fraction $`o(1/M)\le1/(16M)`$ over the full list. No conditioning on a name exception was used to analyze the slopes. A union over at most $M$ terms leaves at least three quarters clean. All bounds are uniform in the core and terms. The list is fixed before any of these choices.
