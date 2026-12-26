# When the two product orders disagree

SIGN · neg-dec25 · 26 December 2026 · [reuse](../../../../../../OBLIGATIONS.md) · [model and exact class count](exchange.md)

Use the exact $`32k+1`$ gate matching circuit of [the parent](https://github.com/amcnamara/research-complexity/blob/399eb3bca9b7882106d9fba6904ab45e37fc024a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-marks/proof.md#exact-optimum-for-linear-circuits). The two product trees each have one leaf per switch. For at most $r$ exchanged subtrees let $U,V$ be the sets of moved leaves in these trees. Write $`b=\lceil2k/3\rceil`$, require $`b\le|U|+|V|\le 2k-b`$, and let $`\delta_r`$ be the minimum of $`|U\triangle V|`$. Under simultaneous exchange with a fresh common negative justification, the minimum number of classes on the full cube is exactly $`2^{\delta_r}`$. The lower bounds still apply with literal transport.

| Product orders | Exponent of the optimum with $r$ disjoint subtrees | First budget giving one class |
|---|---|---|
| Same balanced subproduct | Zero from two pieces | 2 |
| Opposite combs | $`\max(0,b-2(r-1))`$ | $`1+\lceil k/3\rceil`$ |
| Row and column order on $`k=m^2`$ switches in perfect trees | $`\Theta(m(m+1-r))`$ through $`r=m`$ | $`m+1`$ |
| Worst pair of perfect trees, $`r\to\infty`$ and $`r=o(k)`$ | $`(4/9+o(1))k`$ | Linear in $k$ in the worst case |

All circuit choices precede the word and cut choices. The two perfect-tree results also hold with $r$ cut edges and arbitrary two-color grouping of connected components. The disjoint-subtree witnesses below for $`r\ge2`$ can use both positive factors. Any requirement of moving a core row on each side just restricts (1) in [the exchange calculation](exchange.md#reduction-to-two-sets) to nonempty sets. Even a requirement of a piece in each factor with one contributing no core row gives the same restricted optimum. Use its spare node to copy a singleton from the nonempty set. This decreases the discrepancy and raises the total to at most $`k+1\le 2k-b`$.

## An explicit linear threshold for subtrees

A comb takes successive left-associated products. Use the two combs in orders $`1,\ldots,k`$ and $`k,\ldots,1`$. Any disjoint family in the first tree gives one prefix and extra singleton leaves, with the prefix possibly empty. In the second tree it gives one suffix and extra singletons.

If only singletons are taken, $`r\ge b\ge2`$ and the claimed lower bound is trivial. Otherwise there are at most $`r-1`$ extras. If the prefix and suffix intersect, their union is the entire set, so $`|U\triangle V|=2k-|U|-|V|\ge b`$. If they do not intersect, every element of the intersection of the two masks needs at least one extra. Hence

```math
|U\triangle V|=|U|+|V|-2|U\cap V|\ge b-2(r-1).
```

When this is positive, take the prefix of size $`b-r+1`$ in the first tree and $`r-1`$ singleton copies from within it in the second. At $`r=1+\lceil k/3\rceil`$ and above take a prefix of size $`\lceil k/3\rceil`$ and all its singleton copies. This proves the table, including rounding. [Pieces.reverse_comb](Pieces.lean) verifies the lower bound given the prefix and suffix structure.

**Why holes matter.** The second tree can move the same proper prefix as the first with just two boundary cuts, by taking its root but leaving the complementary suffix behind. With the first cut this gives three in total. At $`k=9,r=3`$ the exponent drops from two to zero. [The finite test](controls.py) checks this drop and the disjoint formula for $`3\le k\le10`$ and $`1\le r\le4`$.

### Almost optimal among arbitrary bracketings

Every binary tree can supply exactly $s$ leaves in at most $`1+\lfloor\log_2 s\rfloor`$ disjoint subtrees, for $`1\le s\le k`$. Descend to a smallest subtree with at least $s$ leaves. If it has too many, its larger child has between $`s/2`$ and $`s-1`$ leaves. Take that child and recurse on the deficit in the other. This proves the bound by halving. Consequently any two orders and bracketings can synchronize $`m_0=\lceil k/3\rceil`$ switches with at most $`m_0+1+\lfloor\log_2 m_0\rfloor`$ pieces, using singletons in the second tree.

More generally, as $`r\to\infty`$ the worst exponent over arbitrary ordered binary trees is

```math
\max(0,2k/3-2r)+o(k). \qquad (6)
```

For $`r\gt L=1+\lfloor\log_2 b\rfloor`$ spend up to $L$ nodes to get $`b-q`$ leaves in the first tree and use $`q=r-L`$ singletons within them in the second, until $`q\ge m_0`$ when synchronization is possible. The loss against the comb bound is at most $`2L`$. If $`2\le r\le L`$, aim for $`b-1`$ leaves in the first tree. Use the halving procedure for at most $`r-2`$ steps and for any remaining deficit take a smallest subtree meeting or exceeding it. This last step overshoots by at most $`(b-1)2^{-(r-2)}`$ leaves. Add one singleton within the selected set in the second tree. The total is between $b$ and $`k+1`$, and the exponent is at most $`b+o(k)`$ for growing $r$ in this range. Together with opposite combs this proves (6).

## An explicit threshold with balanced trees and holes

Put $`k=m^2`$ switches on an $`m\times m`$ grid for a power of two $`m\ge2`$. Use perfect binary product trees, one with leaves in row order and the other in column order. Each row is a whole subtree in the first, each column in the second. Let $`d=|U\triangle V|`$ for an arbitrary legal cut. We prove for either disjoint subtrees or nested cuts that

```math
\frac{m(m+1-r)}{54}\ \le\ \min d\ \le\ \frac32 m(m+1-r)
\qquad (1\le r\le m). \qquad (7)
```

Start the context unselected. A partial row of $U$ requires a cut strictly inside that row subtree. Likewise each partial column of $V$ needs a cut inside it. Let their counts be $q,s$. Then $`q+s\le r`$. If neither mask has a whole selected block of its own type, then $`|U\cap V|\le qs\le k/4`$, so $`d\ge k/6`$.

Otherwise at least one further cut is needed along a path to a selected leaf in a wholly selected block. That cut belongs to none of the charged partial blocks. Put $`h=m+1-r`$, $`a=m-q`$ and $`c=m-s`$. Now $`q+s\le m-h`$, so $`a,c\ge h`$ and $`ac\ge mh`$. These are the counts of constant rows and columns, of either value, and their product.

If $`d\ge ac/4`$ the lower bound follows. Otherwise take a majority value among the constant rows. At most $`2d/a\lt c/2`$ constant columns have the other value, by counting mismatches at intersections. Thus the majority value is the same among constant columns, and at most $`2d/c`$ constant rows have the other value. The number of positions where **both** masks have the minority value is at most

```math
qs+m(2d/a+2d/c)\le k/4+4md/h.
```

By balance the minority value occurs at least $`2k/3`$ times over the two masks together. Each mismatch supplies just one such occurrence, so $`2k/3\le k/2+8md/h+d`$. This proves the lower bound in (7).

To attain the stated upper estimate when $`r-1\ge m/3`$, take the first half of the rows with one cut in the first tree. Take their entries in each of $`r-1`$ columns with one cut per column in the second. This is balanced, with $`d=m(m+1-r)/2`$. At $`r=m+1`$ it gives equality of the masks. For $`r-1\lt m/3`$ use the whole first product, adding a singleton on the other side if desired and allowed. The trivial bound $`d\le k`$ suffices.

## Relabel once, then allow all cuts and all bracketings

The grid is explicit. For a stronger obstruction there is a **single pair of orders** for each sufficiently large $k$ such that, simultaneously for all binary bracketings in those orders, all $`1\le r\le k/2`$ and all legal choices including nested cuts,

```math
d\ \ge\ 4k/9-\sqrt{2k\left(2r\ln(ek/r)+\ln(2k^2)\right)}. \qquad (8)
```

Use the identity order in the first product and a uniform random permutation in the second. Read the two masks in position order, concatenating the first and second lists. The two-color string has at most $`2r`$ transitions. In the disjoint model each subtree gives an interval. Even in the nested model each color-changing edge toggles membership on one interval of descendants, introducing at most two transitions. Hence the union over all shapes and choices uses at most

```math
2\sum_{j=0}^{2r}\binom{2k-1}{j}\le 2(ek/r)^{2r}
```

position strings. The count is fixed before drawing the permutation. It allows choosing both bracketings after seeing that permutation.

Fix one such string of sizes $`u,v`$ in the two lists. The intersection size $H$ counts hits on $u$ specified positions by a uniform sample of $v$ distinct indices. For $`p=u/k`$ it has mean $`pv`$, and

```math
\mathbb E d=u+v-2uv/k
\ \ge\ (u+v)-(u+v)^2/(2k)\ \ge\ 4k/9
```

by balance. For $`\lambda\ge0`$, expand the product of $v$ factors $`1+(e^\lambda-1)I_j`$ for the successive hit indicators. The probability of hitting at all of any $j$ specified draws is at most $`p^j`$ by sampling without replacement. It follows that

```math
\ln\mathbb E e^{\lambda(H-pv)}
\le v\left(\ln(1-p+pe^\lambda)-p\lambda\right)
\le v\lambda^2/8.
```

The function in parentheses has value and slope zero at zero and second derivative at most one quarter. For $`t\gt0`$ and $`v\gt0`$ take $`\lambda=2t/v`$ to obtain $`\Pr[d\lt4k/9-t]\le e^{-t^2/(2v)}\le e^{-t^2/(2k)}`$. At $`v=0`$ there is no lower tail. Substituting the square root in (8) and summing over strings gives failure probability at most $`1/k^2`$ at each budget. A union bound over the budgets proves existence. This is a nonuniform choice of deterministic circuitry. No average over circuits occurs in the exchange claim.

**Sharp leading exponent for perfect trees.** Let $k$ be a power of two. Given any two perfect binary trees and $`2\le r\le k`$, take $L$ the largest power of two at most $r$. In each tree use the level of $L$ equal blocks. Choose $`a=\lceil L/3\rceil`$ blocks in the first and $a$ uniform blocks in the second. These use $`2a\le L`$ nodes and satisfy balance. Each index has probability $`a/L`$ of being selected in the second tree independent of the fixed first selection. Therefore some choice has

```math
d\le 2k(a/L)(1-a/L)=4k/9+O(k/r).
```

Together with (8) this gives the table for every growing sublinear budget. The leading constant also holds for literal transport if the guard is grouped by switch and follows the first product tree. Avoid the designated switch in the first selection and take the corresponding guard blocks too. Then $`W=Z=U`$ in (5) of [the exchange calculation](exchange.md#keeping-the-actual-negative-tests). The signed overlaps vanish. Use the largest power of two at most $`r/2`$ for $L$ so $`3a\le r`$ for sufficiently large $r$. This last upper bound specifies how the guard is wired from the beginning.

## How much is conflict at one record?

For $`1\le r\le k/1024`$ and all sufficiently large $k$, (8) gives $`d\ge k/4`$. The limiting fraction at the endpoint of the range is greater than $`0.268`$, and $`r\ln(ek/r)`$ is increasing here. In (4) of [the exchange calculation](exchange.md#repeated-labels-ordered-holes-and-nested-components) we have $`L=80k+6\le82k`$. Thus

```math
R_r\le 2(164ek/r)^r\le 2^{k/32}
```

for large $k$. On any mass $`\eta`$ under the parent law, **one original signed attachment record** consequently needs at least

```math
\eta\,(4/3)^{k/4}\,2^{-k/32}\ \ge\ \eta\,2^{k/16}
```

colors even with fresh justification. The uniform law only improves the bound. Thus the exponential charge survives accounting for all label, position and shape choices, even after removing their contribution to the sum. For each budget the record attaining this lower bound may depend on the assignment.

An equivalent obstruction applies to [the parent's negative-address payment](https://github.com/amcnamara/research-complexity/blob/399eb3bca9b7882106d9fba6904ab45e37fc024a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-marks/addresses.md). For every blocked direction choose a violated test of the common guard, then record a tested zero at the endpoint supplying that justification. In the literal model one can use any clashing transported test. The zero is present positively at the other word. Therefore the sets of paid addresses color each graph. There are only $`4k`$ possible addresses in the guard. Even after restricting to words paying at most $w$ addresses each, the class count is at most $`R_r\sum_{j=0}^w\binom{4k}{j}`$ for $`w\le4k`$. For $`w=o(k)`$ the binomial factor is subexponential, so these words have exponentially small mass. This argument counts actual conflicts with one common signal.

## Checks, comparisons and decision

[controls.py](controls.py) separately enumerates the geometric choices on the two perfect trees for $`m=2,4`$. At budgets from one through $m$ the minimum split counts are $`4,1`$ and $`16,8,4,2`$, respectively, identical with and without holes. It checks the common selection at $`m+1`$. These controls and the comb tests supplement the [actual proof substitutions and Lean checks](exchange.md#verification). The general grid bounds, order argument and asymptotic statements are hand proofs.

* [Kadri, v1.1, 22 December 2026, Lemma 2.1 and Theorems 3–4](https://zenodo.org/records/25533898) is the closest proof substitution comparison. The lemma records an ordered tree of components and the original labels at its holes. It permits independent substitution in the monotone proof there. The signed matching comparison counts distinct negative tests. Here even the weaker request to exchange a single **union** of pieces between two words can cost exponentially many classes. The guard is a computed Boolean value on the positive union and every proof still has just one NOT. No monotone substitution result is contradicted.
* [Enright, Meeks, Pettersson and Sylvester, Theorem 1.1, v4, p. 3](https://arxiv.org/pdf/2108.04786v4#page=3), [EJC 32(2), 2025](https://doi.org/10.37236/11602), give vertex expansion with high probability for the union of two paths in particular at a uniform relabeling. This already supplies a qualitative route **after** the mask reduction. If the expansion constant is $c$, the cut at $U$ has at least $`c(k/3-d/2)`$ crossing edges by balance. The two position strings give at most $`2r`$ transitions in total, and replacing $V$ by $U$ in the second changes at most $`2d`$ edges. Thus $`c(k/3-d/2)\le2r+2d`$. The direct count (8) also gives the sharp leading exponent on perfect trees. We claim no novelty for expansion of two paths.
* [Chew, de Colnet, Slivovsky and Szeider, 2024](https://arxiv.org/abs/2402.00542) also use random reordering and linear treewidth for a resolution lower bound. Their resource is refutation length. Our cost is a partition of accepting proofs of one fixed total circuit. No resolution consequence is inferred.
* **Coverage.** Compared the local proof ledger and program history, the semantic paper index, public primary sources and Lean libraries. Kadri's text was inspected through the [local source index](https://github.com/amcnamara/research-complexity/blob/8a38be06a53dfe79cdd0849087f42779dbc6d9fc/metrics/2026-12-25-circuits/documents.tsv), pp. 2–3 and 9–12. The public deposit was unavailable in the web reader and its DOI did not resolve in the S2AG CS subset. The 10 November 2026 subset lists 33 references and 3 incoming citations at both identifiers for the two-path paper, with 28 and 4 for the reordering comparison. The arXiv metadata window runs through 25 December, Crossref to arXiv through July 2026, with selective updates. These comparisons are for attribution. The proofs do not require external lower bounds. Priority and independent checking remain open.

**Decision for reuse.** Park the proposal that allowing a small collection of simultaneously exchanged proof pieces always controls the cost in terms of original gates and one shared complement. The failure persists for all order-preserving rebracketings of the pair in (8), and even with fresh negative justifications. Permuting one product into alignment changes the circuit and can make two pieces sufficient. For a distinct follow-up, test whether an efficient normalization can align the two factors when their product trees are shared with other consumers. It must charge the resulting copies. The present example gives no lower bound against redesign or on the number of NOTs.
