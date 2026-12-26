# Either single permutation action admits a small integer list

**Candidate theorem.** On $m$ rows and $n$ holes, $`m\gt n\ge1`$, each of the following symmetries separately permits an exact integer proof of support and mass $`2^{O(m)}`$.

* All permutations of rows, with holes named.
* All permutations of holes, with rows named. Here one may even ignore all but $`n+1`$ rows for a $`2^{O(n)}`$ bound.

The proofs are different. They work on **all** $`2^{mn}`$ Boolean boards. A column fixes an empty row or a pair of ones in the same hole and distinct rows, plus any consistent extra literals. Hence either proof works also if a pair in one row and different holes is permitted as a source. We never use this functionality assumption. There are no auxiliary variables, promises or dynamic steps. Everything is a finite signed sum of conjunctions on the original cells, equal to one pointwise. Count support after merging equal terms across sources, and mass as the sum of absolute coefficients. Invariance means equality of every merged coefficient with that of its image.

The bounds below charge unmerged unit copies. Denominator one suffices. After merging, maximum coefficient magnitude is at most this count and needs $`O(m)`$ bits. Each term costs at most $`mn`$ fixed cells including its source and can be specified by two masks of that size. The recursions can be expanded, simplified and sorted deterministically in $`2^{O(m)}`$ bit operations. There is no linear degree claim.

Write $`E(A,K)=\prod_{i\in A,j\in K}(1-x_{ij})`$ for a rectangle of zeros and $`H(A,K)=1-E(A,K)`$ for its hit. Single labels in these arguments denote singleton sets. Each $H$ used as a multiplier costs at most two terms. Products of literal conjunctions collapse duplicate tests and vanish on conflicts.

## Row symmetry by retaining the entire overloaded side

For $`|R|=r\gt h=|K|\ge1`$ first represent

```math
U(R,K)=\prod_{i\in R}H(i,K)
```

using only shared-hole collisions. At one hole the positive column fixing every row there is legal. Otherwise split the named holes into two nonempty halves $A,B$ of sizes differing by at most one. Use

```math
U(R,K)=\sum_{S\subseteq R} E(R\setminus S,A)\,U(S,A)\,U(R\setminus S,B). \qquad (1)
```

Indeed each row either hits $A$ or avoids $A$ and hits $B$. Empty products here equal one. At least one of the two row groups has more rows than holes on its side. Among overloaded sides choose the one with **fewer rows**, breaking ties in favor of $A$. Recurse on that entire group and its holes. On the other group expand each hit as two literal terms. The guard $`E(R\setminus S,A)`$ is one monomial. Each child collision remains legal in the parent.

A row permutation simply permutes the summands and carries the chosen subproblem to the corresponding one. Neither the choice nor the child uses an order of the rows. This changes [Potechin and Zhang, Appendix B, Theorem 29, pp. 17–18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18), which takes the first required number of pigeons on an overloaded side. Using all rows there makes it necessary to price highly unbalanced steps.

For the initial board add the legal row-invariant expansion

```math
1-U(R,K)=\sum_{\varnothing\ne S\subseteq R}(-1)^{|S|+1}E(S,K).
```

### Why the unbalanced steps are affordable

We prove that the collision list for $U$ costs at most

```math
C(r,h)=2^{5r+36\sqrt{rh}}. \qquad (2)
```

The base case costs one. For a branch let $s$ be the retained row count and $b$ the retained hole count. Then $`b\le2h/3`$, and the charge is at most $`2^{r-s}C(s,b)`$. If $`s\le r/2`$, even summing over all $`2^r`$ choices gives at most $`2^{-r}C(r,h)`$. This follows from $`5r-5s-(r-s)\ge2r`$.

If $`s\gt r/2`$, the discarded group must fit in its half of the holes. Otherwise the smaller overloaded group would have been chosen. In particular at most $h$ rows are discarded. The number of such choices, allowing either side, is at most

```math
2\sum_{i=0}^h\binom ri
\le 2x^{-h}(1+x)^r
\le 2^{1+4\sqrt{rh}},\qquad x=\sqrt{h/r}.
```

For the last estimate use $`\ln(1+x)\le x`$, $`\ln(1/x)\le1/x`$ and $`\ln 2\ge1/2`$. In each branch $`5s+r-s\le5r`$ and $`\sqrt{sb}\le\sqrt{2/3}\sqrt{rh}\le5\sqrt{rh}/6`$. This pays the whole sum with at most $`2^{1-2\sqrt{rh}}C(r,h)`$. Adding both classes proves (2). Expanding the empty-row part adds at most $`2^m-1`$. In particular the bound works when all overflow is repeatedly routed into the same half. No division by the number of possible subsets is used.

## Hole symmetry by isolating mixed holes

Now only rows have a fixed order. The main induction proves the full identity on any $`r\gt h`$ subboard. First we need a symmetric way of producing one collision when **every** hole of a specified nonempty set is occupied from two prescribed disjoint sides. Picking one named hole would break the required action. Even using all witnesses independently can cost a product of large factors over the holes.

For disjoint nonempty $A,B$ and nonempty $K$ represent the product

```math
D(A,B,K)=\prod_{j\in K}H(A,j)H(B,j)
```

by a signed collision list invariant under permutations of $K$. Take $`a=|A|`$, $`b=|B|`$, $`k=|K|`$. When both row sides are singletons the product itself is a legal column. Otherwise swap the row sides if needed so that $`a\ge2`$, and split $A$ into named nonempty balanced halves $C,F$. Then

```math
D(A,B,K)=\sum_{T\subseteq K} E(C,K\setminus T)
\,D(C,B,T)\,D(F,B,K\setminus T). \qquad (3)
```

The formula uses the first hit of each hole on side $A$ as in (1), with the hit of $B$ retained. Define $D$ of an empty hole set as one for this formula only. Recurse on the factor with the **smaller nonempty hole set**, giving the first side priority in a tie. The other factor is a multiplier at cost at most four per dropped hole. The guard again costs one.

Write $`u=\lceil\log_2 a\rceil+\lceil\log_2 b\rceil`$. Each split decreases $u$ by at least one on the chosen child. The unmerged cost is at most $`2^{6k+2u}`$. For $`T=K`$ or $`T=\varnothing`$ there is no multiplier cost, and these two branches together use at most half the budget. For all other choices there are fewer than $`2^k`$ branches, each with at most $`4^k`$ multiplier cost and child cost at most $`2^{3k+2(u-1)}`$. The sum uses at most a quarter of the budget. This proves the estimate.

### The full identity and all cross exclusions

For zero holes use the constant one, since every local row is empty. Otherwise split the rows $R$ into balanced nonempty halves $A,B$. Write $`d_j=H(A,j)H(B,j)`$. First expand

```math
1-\prod_{j\in K}(1-d_j)
=\sum_{\varnothing\ne S\subseteq K}(-1)^{|S|+1}D(A,B,S)
```

using (3). For the remaining product, use $`1-d_j=E(A,j)+H(A,j)E(B,j)`$ to obtain

```math
\prod_{j\in K}(1-d_j)
=\sum_{S\subseteq K} E(A,K\setminus S)\,E(B,S)
                         \prod_{j\in S}H(A,j). \qquad (4)
```

In each summand insert a full inductive identity on $`A\times S`$ if $`|A|\gt |S|`$, and on $`B\times(K\setminus S)`$ otherwise. The latter child is overloaded when needed because $`r\gt h`$. A child empty row becomes empty on the full parent by the corresponding $E$ guard. This includes a zero-hole child. A shared-hole collision persists as before. Expand the remaining hits. Everything, including (3), commutes with permutations of holes because the chosen side depends only on sizes and the fixed row order. The summation includes every hole subset.

A convenient bound for this full identity is $`2^{18r}`$ unmerged copies. In the first sum $`u\le r`$, so the mixed part costs at most $`2^{h+6h+2r}\le2^{9r}`$. In (4) the sum of the guard and hit costs is at most $`3^h`$ and child sizes are at most $`2r/3`$. This part costs at most $`3^h2^{12r}\le 2^{14r}`$. These estimates prove the induction. Restricting the row set initially to any $`n+1`$ named rows is legitimate because all empty rows still mention every hole. It leaves the entire hole action intact.

## Replays

[Split.lean](Split.lean) proves the product expansions behind (1), (3), (4) and inclusion-exclusion over nonempty sets in a commutative ring, plus the discarded-side inequality. [Single-action replay](single.py) checks the full multilinear identity by expanding all negatives, legality in the plain model, exact costs and invariance by all adjacent swaps. Every displayed list uses denominator one. Each of the two constructions fails the opposite symmetry on every tested board after the first. The last column is the maximum total degree for both lists.

| Rows | Holes | Row action support, mass, peak | Hole action support, mass, peak | Degree |
|---|---|---|---|---|
| 2 | 1 | 4, 4, 1 | 4, 4, 1 | 2 |
| 3 | 2 | 21, 21, 1 | 31, 35, 3 | 6 |
| 4 | 2 | 57, 57, 1 | 53, 55, 2 | 8 |
| 4 | 3 | 188, 194, 2 | 520, 568, 4 | 12 |
| 6 | 3 | 2,819, 2,924, 3 | 1,704, 1,908, 6 | 18 |
| 5 | 4 | 1,705, 1,795, 4 | 7,971, 8,543, 23 | 20 |

The three-row, two-hole board is the first failure of each opposite symmetry in this sequence. The counts at six rows and three holes use all six rows in both procedures. Exact recurrences for unmerged copies were also tested through 64 holes for one surplus and twice as many rows. At 128 rows and 64 holes the unmerged row and hole counts use 448 and 328 bits respectively. No optimality is claimed.
