# First overflow with two or three continuations

[Enumeration](overflow.py) · [Local identities and degree](Overflow.lean) · [One-axis comparison](../ge-primal-actions/single.md)

There are $n$ holes and $`2n`$ rows. Use any fixed $`n+1`$ of the rows, with both axes ordered. The identities hold on every Boolean board. The plain model allows empty rows and same-hole collisions. The functional model adds pairs of marks in one row. Let $`F(n)`$ and $`P(n)`$ be the numbers of signed unit occurrences in the functional and plain constructions below. For natural logarithms we obtain

```math
\begin{aligned}
\log F(n)&=2n\log 2-\frac{(\log n)^2}{4\log 2}+O(\log n),\\[0pt]
\log P(n)&=2n\log(1+\sqrt 2)-\frac{(\log n)^2}{4\log 2}+O(\log n).
\end{aligned} \qquad (6)
```

Both have degree at most $`2n^2/3+8n`$, also bounded by the used rectangle $`n(n+1)`$. The functional list has **distinct masks**, so its merged support and mass both equal $`F(n)`$ and its peak is one. The plain list can merge and cancel. Its support and mass are at most $`P(n)`$. Both lists have denominator one. The comparison is between explicit constructions. No optimal exponential base or separation between the two optimal integer costs is asserted.

## The same split, two orientations

A call on $k$ holes uses $`k+1`$ rows. Any holes omitted from the parent on a retained row are already forced to zero there. Thus a local empty row is a valid empty-row source after lifting. With no holes return a local empty row. For one hole with marks $`x,y`$ return $`(1-x)+x(1-y)+xy`$.

For $`k\ge2`$ use the identity

```math
1=M_A+M_B-M_AM_B+(1-M_A)(1-M_B), \qquad (7)
```

where $`M_A,M_B`$ are the all-negative conjunctions for the two halves of a line, of sizes $`a,b`$. The last product is a list of $ab$ pair terms. Specify the first mark in each half and exclude positions before each first mark. This is exact for any multiplicity. Prefix multipliers below consist solely of negative literals. All terms and their signs are determined in advance by expanding (7).

### Functional construction

Split the holes into halves $`A,B`$ of sizes $`a=\lfloor k/2\rfloor`$ and $`b=k-a`$. Process the rows in order. On row $i$ emit the last two terms in (7) with the current prefix. The negative term is the empty row, and the positive products are **within-row** violations. Continue with two summands.

* Multiply by $`M_B`$ and assign row $i$ to $A$.
* Multiply by $`M_A`$ and assign row $i$ to $B$.

Assigning a row to a side means excluding all marks outside that side. It requires no hit inside it. As soon as $`a+1`$ rows have been assigned to $A$, recurse on those rows and $A$ alone. Do the same at $`b+1`$ for $B$. The omitted suffix needs no further tests. One side overflows by row $`k+1`$. Guards from the earlier assignments remain in the product and make child empty rows legal.

### Plain construction

Here split the **rows** into halves $`A,B`$ of sizes $`a=\lfloor(k+1)/2\rfloor`$, $`b=k+1-a`$. Process the holes in order. The positive products in (7) are now same-hole collisions. The negative product is an empty **hole**, which is unavailable as a source. Keep it as a third continuing summand.

* $`M_B`$ excludes the hole from $B$.
* $`M_A`$ excludes the hole from $A$.
* $`-M_AM_B`$ excludes it from both and reverses the sign.

Stop when $a$ holes have been excluded from $B$ or $b$ from $A$, giving the former event priority on a tie. Each processed hole advances at least one count. Avoiding both thresholds allows at most $`a+b-2=k-1`$ steps. At the first threshold for $B$ recurse on all $b$ rows there and the $`k-a=b-1`$ holes still available to them. At the other threshold the child has $a$ rows and $`a-1`$ holes. All exclusions from discarded rows remain as literal guards. In particular the both-miss branch can advance both counts with one negative mask.

**Role of functionality.** Keeping only two continuations in the first orientation uses the within-row correction. If that term is dropped, a row hitting both halves gives zero on the right of the modified (7). The missing value cannot be paid from any plain violation confined to that row, which is nonempty and contains no two-row witness. Transposing moves the extra expense to the negative product, payable by another branch. The plain construction still has exponential total cost, so functionality is unnecessary for that order bound.

## No merges in the functional construction

We show inductively how to read a raw occurrence from its final mask, including its sign. The one-hole case is immediate. At a larger call, restrict attention to its rectangle. The rows with at least one fixed cell form a nonempty prefix. At most one row is forced entirely zero. These facts follow directly from the split, since a guard keeps all cells of the assigned half free until recursion, and the child uses only assigned rows. A mask consisting solely of one fully empty row occurs only for the first row of the call. A recursive branch already has guards on at least two distinct rows.

1. Positives on both sides indicate an immediate pair term. Their locations and the earlier row guards determine the branch. Otherwise, if any positive occurs, its side is the child side.
2. For each touched row look at the set of holes not fixed to zero. Except at an immediate pair term, each nonempty such set lies in exactly one half and identifies the assignment of the row. A proper nonempty subset of that half also identifies the child side, since only the child further restricts the assigned cells.
3. Suppose neither of these rules finds a child side. There are no positives, and each touched row either retains a full half or is fully empty. In a recursive branch the child has only one bare empty row as its entire mask, hence the empty row is **first** among the child rows. Since there are at least two child rows, it cannot be last in the processed prefix. Thus an empty last row identifies the immediate negative term of (7). Otherwise the last row is the overflow row and identifies the child side.

For a recursive occurrence the completely empty row, if present, belongs to the child. All assignments in the prefix are now known. Restrict to the child rectangle and apply induction. There is no dependence on row or hole invariance in this reconstruction.

## Exact counts and degree

Let $`L(u,v)`$ count leaves during one split, before expanding the children, where $`u,v`$ are the remaining counts to the two stopping events. The boundary value is one when either count reaches zero. For the functional version take $`u=a+1,v=b+1`$, and for the plain version take $`u=a,v=b`$. Write $`w=1`$ and $`w=2`$ respectively. Then

```math
\begin{aligned}
L(u,v)&=L(u-1,v)+L(u,v-1)+(w-1)L(u-1,v-1),\\[0pt]
L(u,v)&=\sum_{t=0}^{\min(u,v)}\binom ut\binom vt w^t .
\end{aligned} \qquad (8)
```

The second line follows by two applications of Pascal's rule, including the boundary. These are binomial and Delannoy counts. There are $`(L-1)/w`$ internal nodes since each has $`w+1`$ children. At each node pay $`ab+1`$ outputs in the functional case and $ab$ in the plain case. At each leaf pay the raw list length for its child. The guards and child use disjoint cells, so these are exact raw counts, computed with the stated tie rule in [the replay](overflow.py).

For $`p=\sqrt w/(1+\sqrt w)`$ and independent $`U,V`$ binomial with parameters $`(u,p)`$ and $`(v,p)`$, (8) is $`(1+\sqrt w)^{u+v}\Pr[U=V]`$. The equality probability is $`\Theta(k^{-1/2})`$. For equal lengths the upper bound is the largest point probability by Stirling at the mode. For the lower bound sum squared probabilities on an interval of $`O(\sqrt k)`$ points carrying at least half the mass by Chebyshev, then use Cauchy–Schwarz. For lengths differing by one, require the additional trial to fail for the lower bound. The same maximum bound applies for the upper bound.

Writing $T$ for the corresponding raw length, the logarithm at size $k$ is therefore

```math
k\log(1+\sqrt w)-\tfrac12\log k + \log T(j)+O(1)
```

as an upper estimate with the more expensive child size $j$, or a lower estimate with the cheaper one. Indeed all child sizes are $`k/2+O(1)`$, and even the cheaper child has exponential length by its own first split. This absorbs the polynomial number of outputs per internal node, uniformly up to enlarging constants for small calls. On either path the sizes are $`k_i=n/2^i+O(1)`$ through $`\log_2 n+O(1)`$ levels, summing to $`2n+O(\log n)`$. Their log sum over nonterminal calls is $`(\log n)^2/(2\log 2)+O(\log n)`$ by summing the arithmetic progression. This proves (6).

In the functional version a continuing prefix fixes at most $`(k+1)b`$ cells. A local output costs at most $`kb+k`$ cells including its source. In the plain version there are at most $b$ exclusions on $A$ and $a$ on $B$. A local output uses at most $`a+b`$ further cells when the counts are at most $`b-1`$ and $`a-1`$. Thus $`2ab`$ bounds the local degree including any guards. In both versions local charge is at most $`(k^2+3k)/2`$, and a child has at most $`(k+1)/2`$ holes. Induction gives the claimed degree bound, using the inequality for $`k\ge2`$

```math
\frac{k^2+3k}{2}
+\frac{2}{3}\left(\frac{k+1}{2}\right)^2+8\frac{k+1}{2}
\le \frac{2k^2}{3}+8k .
```

Each mask takes $`O(n^2)`$ bits, and each merged coefficient takes at most $`O(n)`$ bits in the plain version and constant bits in the functional version. The two expansions can be enumerated and sorted in $`2^{O(n)}`$ bit operations.

## Cost against the plain competitors

[Potechin and Zhang, ICALP 2024, Appendix B, Theorem 29](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=17) give a plain unary construction of size at most $`2^{5(n+1)}`$. One can always ignore extra rows. Our functional procedure charges the two local exceptions immediately, uses only misses as guards and stops before assigning unused rows. The [earlier group argument](../ge-surplus-degree/groups.md) at `862fa2450a5757a409f13fe3e07500c0e1ce6c72` used the plain hit expansion inside each overflowing group to address a degree cap.

The [one-axis constructions](../ge-primal-actions/single.md) at `383308e24364d7e694154972f7a6edaefafa63d7` already supply $`2^{O(n)}`$ **plain** lists with either axis separately invariant at $`2n`$ rows. Their row construction keeps whole overloaded groups and expands the discarded hits. Their hole construction handles a set of mixed holes together to respect all hole permutations. Our transposed version pays one mixed hole immediately and stops at the first possible recursive call. These ordered choices give up the invariance guarantee. Thus the new comparison is an explicit cost and peak bound with a different mechanism. It does not establish a first exponential-order integer upper.

Here are the bit lengths of the unmerged **counts**, distinct from bits per coefficient or total encoding length. The first two columns use $`n+1`$ rows and work unchanged on $`2n`$ rows. The remaining four use [the pinned competitor's recurrences](../ge-primal-actions/single.py). Restricting the row-invariant list to $`n+1`$ named rows preserves legality but loses full row symmetry on $`2n`$ rows.

| Holes | Functional | Plain | Row action on $`n+1`$ rows | Hole action on $`n+1`$ rows | Row action on $`2n`$ rows | Hole action on $`2n`$ rows |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 18 | 18 | 26 | 31 | 45 | 37 |
| 16 | 33 | 37 | 55 | 65 | 99 | 80 |
| 32 | 65 | 75 | 115 | 131 | 212 | 164 |
| 64 | 127 | 154 | 236 | 262 | 448 | 328 |

Small counts can go the other way. On five rows and four holes our functional list has support and mass 655, whereas our plain list drops from 399 occurrences to support 360 and mass 363, with peak two. Equation (6) compares **raw** lengths asymptotically. These measurements give no lower bound on a competitor after merging.

The [one-axis support bounds](../ge-primal-actions/support.md) at `2a8610beeb92b1225a7ecf5d9209c85c3a5f28e5` give at least $`2^n`$ under row closure and $`(4/3)^{\lfloor n/2\rfloor}`$ under hole closure at $`2n`$ rows. Without closure their target is a union of translates. We use neither rate for the [unrestricted lower bound](restriction.md).
