# Completing an early acceptance

Fix the [printer parameters](printer.md#scales). Consider one listed error $Y$ certified by a particular term outside [the charged exceptions](load.md), lying at an acceptance of the [affine partition](partition.md). Thus there are at most $C$ revealed selectors, at most $B$ affine equations and the fixed bits and maps of the accepting region. All points of the larger region satisfy the affine predicates. The original term also has arbitrary relations on at most $h$ name fields. We must maintain those, the certificate pins and the loop property.

## Making the proper links small

Begin with [the stripped prohibitions](load.md#what-remains-after-copying). They have total weight at most $`z^{H_h}`$ with weights $`m^{-|e|}`$. Every literal in them disagrees with $Y$ at its slot. Work with an antichain, always deleting supersets and duplicates. Process sizes $r=h,\ldots,2$. For any nonempty proper center $C'$ of a current size-$`r`$ pattern, use the link weight

```math
L_r(C')=\sum_{e\supsetneq C',\ |e|=r}m^{-|e\setminus C'|}.
```

As long as one of these weights exceeds $`\eta_r=z^{-2}`$, replace all extensions by the prohibition $C'$ itself. This strengthens the constraints and preserves disagreement. Only lower arities are added. This pass has **no** probabilistic exception. The listed print itself still satisfies all prohibitions.

Write $`\lambda_r`$ for the total weight at arity $r$. On reaching that arity the weight at all sizes at most $r$ together is at most $`z^{H_r}`$. Indeed each new center costs less than $`1/\eta_r`$ times the weight discarded at size $r$, and discarded patterns at that size are never added back. Therefore the mass passed to all smaller sizes together is at most

```math
z^{H_r}(1+1/\eta_r)\le z^{H_r+3}=z^{H_{r-1}}.
```

The final bounds are $`\lambda_r\le z^{H_r}`$ and $`L_r(C')\le\eta_r`$ for every applicable size and nonempty proper center. By [the finite expansion](expansion.md), the proper link maxima alone suffice for the link part of the loop estimate. The expansion length depends on the final small power of $u$ in those bounds. It affects only the counting proof.

## Positions to preserve

Use the sums over records and labels from [the sparse hypotheses](sparse.md#hypotheses), initially with denominator $m$. Reserve every position having a record of weight above $`z^{-H_1-4}`$ and every label with weight above that threshold. There are $`O_h(z^{2H_1+4})`$ such positions in all, since each pattern contributes to at most $h$ records and $h$ labels, and total weight is at most $`h z^{H_1}`$. Reserve the positions of the at most $n$ pinned records and at most $C$ revealed records. Include $H$ and close under **all** names of $Y$ in the two records of every reserved position. We will copy both records unchanged at each reserved position.

As in [the parent reduction](../bit-paired-exclusions/completion.md#what-is-fixed-at-an-accepting-region) at `5f6cba3b3760eef17c89f1a0002e2fb7c4fa29a7`, substitute these records and fixed bits into the affine equations. While a combination has nonzero name part supported on at most $B$ remaining records, add their positions to the starting set and close again. Each such step drops the dimension of the span projected onto remaining name bits. Thus at most $`B^2`$ starting positions are added. Every combination with a nonzero remaining name part now touches more than $B$ records. All equations are consistent because of the print $Y$.

Write $W$ for the final closed set. By [the bounded depth](printer.md#choosing-names),

```math
|W|\le p+(n+C+B^2+O_h(z^{2H_1+4}))\sum_{i=0}^{T+1}6^i=O_{a,d,h,w}(n).
```

Here $`z^{L_0}\le n`$, $`L_0=4(H_1+10)`$, and all layer counts are bounded at fixed parameters. Every prohibition touching a slot in $W$ can be removed because it disagrees there.

## Keeping both choices of a pivot legal

In the remaining coefficient matrix choose a basis of truth columns first, then extend to a column basis with name bits in distinct records. If the span is still proper, a functional vanishing on it but nonzero on the column space gives a combination with nonzero name part and zero truth part. It meets more than $B$ records, so some new record has a column outside the span. This proves the asserted choice with at most $B$ columns altogether.

Let $V$ be their positions, including truth pivots. Write $U$ for all remaining positions outside $`W\cup V`$, with $`u=|U|=m-O_{a,d,h,w}(n)`$. Only names in $U$ will be used at both $V$ and $U$. Discard any prohibition requiring a different name there.

Choose names greedily in both records at each position in $V$. Use one value for each slot except that a name pivot needs **two** values differing in its specified bit. Avoid every previously offered value in the same record. Also exclude any value that could complete a prohibited pattern using earlier offered literals, irrespective of the choices made between alternatives.

Unary bans cost at most $`m z^{-H_1-4}`$ at the current record. For any nonempty subset of earlier literals the number of banned last values completing a size-$`r`$ pattern is at most $`m\eta_r`$ by the proper link bound. There are $`O_h((1+B)^h)`$ subsets to consider because at most $12B$ literals have been offered. In particular the number of available values is at least

```math
u-m z^{-H_1-4}-O_h\big(1+(1+B)^h m\max_{r\ge2}\eta_r\big)\gt m/2
```

eventually. The bit flip is a permutation of the $m$ low-bit words, so two available labels differing in just that bit exist, as in [the bit-pair lemma](../bit-name-exclusions/Supply.lean) at `08640bbcb545680505fe123c19ff1e2015314e63`. A pattern never asks for two values of the same slot.

## Conditions on the free block

Keep all prohibitions entirely in $U$. For each one touching $V$ which could match offered choices there, prohibit its remainder in $U$, even if the simultaneous choices will later be unnecessary. A remainder cannot be empty by construction of the choices. Discard redundant supersets and duplicates.

We verify [the refined sparse hypotheses](expansion.md), now using $u$ as denominator. Changing from $m$ to $u$ costs bounded factors in every estimate because $h$ is fixed and $u/m$ tends to one.

* For the original restrictions internal to $U$, total mass is $`O_h(z^{H_1})`$. Record and column maxima are $`O_h(z^{-H_1-4})`$ by reservation. Their squared sums are bounded by multiplying each maximum by at most $h$ times the mass. Every proper link has weight at most a constant times $`h z^{-2}`$ by the promotion bounds.
* All additional restrictions together have mass $`O_h((1+B)^h\max_{r\ge2}\eta_r)=O_h(z^{-1})`$ eventually. Indeed first fix a nonempty subset of the offered literals on $V$ and use its link bound. The same estimate holds for every nonempty proper link of the additional family, by adjoining its center to the chosen subset before using the original bound. Row and label sums for the additional family are each bounded by $h$ times this mass in aggregate. Combining the two families costs at most a factor two on the squared row and label sums.

Thus all required maxima are $`O(z^{-1})=O(u^{-1/\tau})`$, and $`z^{H_1}=o(\sqrt u)`$. These statements are uniform in the listed witness and the locations of the pivots.

## Counting the products

Use any of the [allowed prints with just the zero loop](guards.md) on $U$ counted under [the refined hypotheses](expansion.md#applying-the-comparison-to-the-output-constraints). Start with one choice per pivot and arbitrary remaining truth bits at $V$. The difference from the witness right hand side belongs to the column span, so there is a unique set of basis toggles solving all path equations. All names remain legal and compatible with the prohibitions. The free truth slots are the physical truth entries in their fixed order. Revealed records are unchanged. The leading bits are zero since $m\in H$ and no name used by the witness equals $m$.

Both $W$ and $U$ are closed and each independently forces zero in a mutual tail. All outputs at $V$ read only $U$, so the remaining coordinates vanish too. Zero has its loop, and the first three background successor tables are zero on $H$. We have stayed on the required slice. Each completion preserves the pins and the term, so the [certificate implication](evidence.md#claim) makes it an error.

Reading back $U$ distinguishes these completions. Their number at this one core is at least

```math
F_u^{2u}\exp(-O_{a,d,h,w}(1+z^{H_1}+\log u))
\ \ge\ F_m^{2m}2^{-O_{a,d,h,w}(n\log m)} .
```

Indeed $m-u=O(n)$, $`\log(F_m/F_u)=O((m-u)/m)`$ and $`z^{H_1}\le n`$. By the [promised count](clock.md#distinct-promised-mass) this forces an error fraction at least $`2^{-\gamma m-O_{a,d,h,w}(n\log m)}`$, over budget since $`n\log m=o(m^\epsilon)`$. This rules out the assumed accepting hit.

## Why the first estimate gave a larger degree

The [direct estimate](sparse.md) needs a squared sum over all proper links. One can obtain this by using alternative exponents $`H'_h=A(h+1)`$, $`H'_{r-1}=2H'_r+4`$ and thresholds $`\eta'_r=z^{-H'_r-2}`$, resizing $`L_0,\tau`$ accordingly. Indeed each size passes at most $`z^{H'_r}(1+1/\eta'_r)\le z^{H'_{r-1}}`$ weight to the smaller sizes. Before choosing pivots one then has

```math
\sum_{C'\ne\varnothing}m^{-|C'|}\left(\sum_{r=2}^h L_r(C')\right)^2
\le h\sum_{r=2}^h \eta'_r 2^r\lambda_r=O_h(z^{-2}).
```

Use Cauchy across arities, then one copy of each link bounded by its own maximum. Each size-$`r`$ pattern contributes to at most $2^r$ centers with the same weight after multiplying by $`m^{-|C'|}`$. [Links.lean](Links.lean) checks this inequality with $q=1/m$ given the caps. Additional restrictions from the pivots have both total weight and maximum proper link of order $`O_h(z^{-1})`$, so the same calculation suffices for those. This gives the direct route with an exponent growing as $`O_{a,d,w}(4^h(h+1)^8)`$. The main claim uses only the smaller [linear increments](printer.md#scales).
