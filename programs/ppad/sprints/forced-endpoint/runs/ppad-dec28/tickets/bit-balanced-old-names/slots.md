# A width gap when the names can go to different rows

Suppose each successor name field is fixed or comes from a single old name slot. For $`h\in\{S,P\}`$, let $`W_h`$ map old coordinate indices to target coordinates. A field assigned to a slot in list $h$ with name $x$ must read $`W_h(x)`$ using literals on **that slot alone**. Use the same $`W_h`$ across slots of that list. The two functions need not be injective, distinct or have disjoint ranges. Either column can go anywhere, with arbitrary omissions and repetitions. Permit arbitrary literal tables, headers and target predecessor, subject to validity. In this class the [balanced problem](uses.md) has the bound

```math
                              n\ge (8/3-o(1))m .
```

Unlike [the stronger bound for two disjoint ranges](banks.md), this allows the two ports of a reciprocal test and their changing offsets to land in unrelated rows. A protected set may contain **both** ways to address the same old index. We will then pay for the spare references using additional output rows.

## One family of prints

Use [the controls](controls.md) with the optional witness, [the address tests](reach.md#tests-with-one-common-witness) and the two directions of [zero supply](banks.md#separate-the-old-uses). In addition to the aligned low bank of $s$ cells below the ordinary segment provide an aligned bank above it, with the same XOR tables. Allow $`0,t,r,t\oplus r`$ using two dedicated supplies per cell. Supply tag copies and core zeros on either side for companions. Provide at least $s$ slots in each direction for absorbing missing uses. This costs $`O(s)`$ as before. Use fixed positions, triple directions and sorted truth tables across all tests, including the earlier comparisons. The tables are chosen before the printer. The direction quotas need no prescription on the earlier tests. No new test changes the hole pattern.

Suppose $`3n+30b\le8m`$ with $`b=\lfloor\rho m\rfloor`$ for some sufficiently small fixed $`\rho\gt0`$. All estimates below are for sufficiently large $m$. Let $J$ count fixed fields and let $`M,d`$ count omitted old slots and copies beyond the first at the other fields. Fix one representation satisfying the hypothesis throughout. Then

```math
                       2n+M=4m+d+J,\qquad M\le b .
```

The second inequality follows from the [successor omission bound](uses.md#one-or-three-edges-suffice-for-the-successor) since an omitted ordinary slot loses $k$ low positions from the name fields. Only $`O(m)`$ bits can be copied elsewhere in the successor. There are $`O(s)`$ nonordinary slots.

Let $c$ count indices with $`W_S(x)=W_P(x)`$. The union of the two images has size at most $`2m-c`$, so [the address bound](reach.md) gives

```math
                              2m+c\le n+b .
```

This will pay for coincident addresses even when most of the two ranges overlap.

## Rows for the exchanges

Draw arrows only for the $J$ fixed fields. Mark the colour, all rows of fixed outdegree above $`\lceil100/\rho\rceil`$, all rows with more than that many preimages counted over both $`W_h`$, and both images of every nonordinary index. There are at most $b$ marked rows since the two degree sums are at most $2n$ and $2m$ respectively and the last contribution is $`O(s)`$. Apply [the same removal](reach.md#charging-fixed-reads), retaining marked rows or those reading into the current set via outgoing fixed arrows. Stop at a round of loss at most $b$ among the first $`\lceil n/b\rceil`$ rounds. For the retained set $U$ with $j$ fixed fields we have

```math
                  |U|\le j+2b,\qquad 2|U|-j\le J+4b .
```

Outside $U$ every row has bounded forward reachability by fixed arrows including itself, entirely outside $U$. The reverse multiplicity is bounded too. Every reached row represents boundedly many old indices via $`W_S,W_P`$, all ordinary.

Use ordinary slots occurring exactly once whose output row lies outside $U$. Exclude slots having at least $`k/3`$ low positions copied into non-name positions of the successor. This last cost and the nonordinary cost together are $`o(m)`$. Writing $l$ for the total number of excluded slots, including omissions, repeated slots and those lost to $U$, gives

```math
                            l\le M+d+J+5b .
```

Consider consecutive ordinary indices $`i\lt j`$ with either list at the lower and the opposite list at the upper. The lower negative and upper positive slots are the ports. The other two slots are the offsets. Require both ports and at least one offset to survive. A slot is a port in at most one candidate and an offset in at most one. Thus for the number $K$ of remaining candidates,

```math
                 4m\le 2K+3l+4b,\qquad K\ge17b .
```

Here the $4b$ covers all boundary and nonordinary indices. The second estimate follows by the field count and assumed width. Keep a linear number with the same choice $p$ of surviving offset, lower positive for $`p=0`$ and upper negative for $`p=1`$.

For each candidate take the forward closures of its three specified output rows. Keep their union, and separately a set of old indices consisting of $`i,j`$ and all preimages of this union in either list. Both sets have bounded size. Each target row and old index belongs to boundedly many candidates by the two field positions per row, bounded reverse multiplicity and the two images per old index. Greedily keep $`\Omega(m)`$ candidates disjoint in both kinds of sets. This allows both images of an index in the **same** set.

## A reserve of individual slots

We also need many ordinary slots occurring exactly once whose output row has **no outgoing fixed arrow**, is unmarked and is not a common address $`W_S(x)=W_P(x)`$. Such a row can be protected alone. This count is independent of which candidates are used. Each tail of a fixed arrow costs at most two slots and each coincident address costs at most two. For the number $Q$ left,

```math
 \begin{aligned}
           4m&\le Q+M+d+2J+2c+3b,\\[0pt]
           Q&\ge50b .
 \end{aligned}
```

The $3b$ covers marked rows and nonordinary slots. The lower bound follows by $`d+J=2n+M-4m`$, $`2m+c\le n+b`$ and $`3n+30b\le8m`$. The reserve does not need editable low digits. The protected set of an individual slot is its output row. Its old index set consists of its record index and all preimages of that row. Again sizes and multiplicities are bounded. We will use only $`O(s)=o(m)`$ candidates and extra slots. Select the latter greedily disjoint from the selected candidates and one another in both kinds of sets.

## Implementing the switch

Use the default flag and enable the common witness $r$. Use $`A_0=\lfloor\lambda s\rfloor`$ switches for a sufficiently small positive constant $`\lambda`$. Each has two possible demands $`a\in\{0,1\}`$. Use two candidates per demand, one for the reciprocal pair and one just for its surviving offset as the mask. All four candidates have the chosen $p$.

For the pair let $`x,y`$ denote the lower and upper outputs on a mutual edge. Use the ports and offsets so that $`x=D(A,y)`$ and $`y=D(x,B)`$, with $`D(u,v)=u\land\neg v`$. Write $g$ for the passing condition, true when idle and $`r=a`$ when activated.

| Offset choice | Lower positive $A$ | Upper negative $B$ |
|---|---|---|
| $`p=0`$ | $`t\land\neg g`$ | $0$ |
| $`p=1`$ | $t$ | $`t\land g`$ |

The equations hold exactly for

```math
                  (t=0\ \lor\ g=1),\qquad x=p\land t,\quad y=0 .
```

Give the other old records of these two indices $`p\land t`$ and zero respectively, with dedicated low tag or zero and high zero inputs. The fixed offsets in the table also use dedicated supplies. The variable offset trades its idle and active addresses with the mask's offset. Use the low bank for a positive slot with a high tag as the mask companion, or the high bank for a negative slot with a low zero as companion. This always masks to zero. The two required signals belong to the four available bank types because $`r=0`$ at tag zero. Choose a low digit level free of successor non-name occurrences at both offsets, and two fresh cells differing just there. As in [the reciprocal test](banks.md#a-reciprocal-test-with-exact-loads), more than one third of the levels are available, with $`s/2`$ disjoint pairs at each. The other slots of the unused records stay at zero except for the companion in the mask record.

Activating a demand changes exactly two digits and preserves the entire load vector. The protected rows for a switch start with the four candidate sets above. These sets already include all port and changing offset rows. In particular the ports need not be in the same rows as the offsets.

## Paying all four reads

Take the union of the initial protected sets. Call an old index represented if one of its two images lies there. Each such index belongs to a unique switch, including when both images occur. Clear both records at the selected and represented indices and their immediate ordinary neighbours with dedicated low and high zeros before installing the tests. No unmodified row then reads a represented index. The only compulsory core reads of these indices are reciprocal ports, in their own switch's protected rows.

For an index $z$ with **both** images protected, pay every missing use with one reserve slot. At most four are needed. Give this slot to the same switch, adding its singleton output to the region. Choose as above to avoid intersections. Place $z$ in that slot. For a positive slot use a high tag companion, and for a negative slot a low zero companion. The resulting $D$ is always zero. In the positive case $z$ vanishes at tag zero, since it is a cleared position or one of the controlled positions just analysed. Clear both records of every new reserve or newly represented index and their immediate neighbours in the same initial clearing, before installing the specified records. Disjointness keeps the new reserve records distinct from all earlier selected and represented indices. The positive companion argument therefore has no circularity.

No new double coverage arises. A reserve row is not a common address, and its preimages do not occur in any other selected set. For every index with only one image protected, assign all remaining uses to zero triples absorbing in the other list. These reads then miss every protected region. The number of prescribed uses, extra records and clearings is bounded by a constant times $`A_0`$. Choose $`\lambda`$ small enough to fit each direction quota, all supplies and bank pairs. Fill the other deficits arbitrarily. Keep that assignment throughout the settings. In particular no helper, disabled record, mask or balancing name changes as a side effect of an exchange.

At tag zero there is exactly the source edge. At tag one each passing witness gives a unique blue–red–blue path, with matching red data on both edges. The ordinary equations above fix both values at every selected index. All other ordinary values vanish by the clearing and induction on the positive inputs. The remaining words are forced by [the controls](controls.md). Set all but two switches idle and demand $a$ and $`1-b'`$ respectively. This gives exactly one old edge for $`a=b'`$ and three otherwise.

Every actual successor field reading a protected region outputs inside it. For fixed fields this is closure. For fields using an old name this follows from charging **all** reads of the represented indices, including every preimage when the encoding is not injective. Differences of successor records on changing a switch lie inside its own region. The colour lies outside. The [predecessor list and crossing proof](reach.md#safe-exchanges) now applies since $`A_0(A_0-1)\gt n(3+5C)^2`$ eventually, for record length $`C=O(\log m)`$. This contradicts the common total on these tests. Letting $`\rho`$ be arbitrarily small proves the bound.

## Checks and first missing step

[Slots.lean](Slots.lean) checks both counts, the two reciprocal orientations and the extra reads. Its five axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The combinatorial interpretation and deduction for the full graph are by hand.

[slots.py](slots.py) checks a small version switching directly between active demands. It assigns the three remaining references at each of two lower indices to separate masked records, checking both columns and list choices, including the nonzero lower output at tag one. It checks $128$ full prints at $`1{,}629`$ old coordinates, $`6{,}516`$ references and $`84{,}708`$ bits each. Half have a single edge and half have three. The separate [three-setting tests](banks.py) exercise idle exchanges and directed deficit assignments.

If a field uses parts of different old names or a slot-specific encoding, avoiding both images of an index no longer accounts for every way its digits could affect an address. The proof supplies no estimate for these additional reads.
