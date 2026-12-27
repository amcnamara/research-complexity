# Two source rows per output port still force isomorphism

**HOST · compare · computer-assisted candidate.** Let $G,H$ be simple connected four-regular graphs, with arbitrary fixed odd charges, of orders $v,V$. A monotone map of the two full promises in the direction $`G\to H`$ must have $`V\ge v`$ if **each individual target port** reads at most two source rows. At equality the graphs are isomorphic. The two rows may vary across all ports, including within a single target row. No limit is imposed on size or sharing for this statement.

Consequently the [fixed pair](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/result.md) has **no such equal-order map in either direction** at all sufficiently large orders. Keep the same data and first-core singleton charge. The [triangle difference](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/rigidity.md#fix-the-common-order-to-give-a-gap) is $`\lfloor v/(10A)\rfloor-1`$. The earlier one-row proof used deletion or changing a single tuple. The new count below uses many more negative words. It depends on an explicit finite inequality tested by [pairs.cpp](pairs.cpp).

## Positive points and negative tests

A row consists of the sixteen ports indexed by a vertex's four incident bits. Write $`A(x)`$ for the point with each row enabling just the tuple of the edge assignment $x$. A positive contains such a point. A negative is contained in the word of tuples passing local parity checks for one set of two-entry Bob tables, with the prescribed public charges. Arbitrary answers on gap inputs are free. The monotone map must send all positives to positives, all negatives to negatives, with zero error.

For each $x$ choose one coherent witness $`y(x)`$ enabled in the image. Call its one port in each target row **selected**. A first check is to erase a single row $u$ of $`A(x)`$. The new word is negative, since constant tables can meet the charges after toggling the empty row's demand. Thus the selected ports must jointly read every row. They can do so with many shared pairs. Just counting reads does not resolve this case.

Fix a mask $D$ of source edges. Write $`D_w`$ for its four bits at $w$. For every $u$ consider the source word whose row $w$ accepts

```math
D_w\cdot z = D_w\cdot x_w + [w=u]
```

over the binary field. These are full Bob words. The right sides sum to one since edges cancel twice. Use $D$ as the table slopes and realize the even differences from the fixed charges as edge offsets on a spanning tree. Thus no selected target witness may survive intact. At least one selected port that reads $u$ must turn off. A port omitting $u$ stays on by monotonicity.

Choose $x$ uniformly, then $D$ independently and uniformly. Count only tests at $u$ with $`|D_u|\ge2`$. The expected number requiring a rejection is $`11v/16`$. In particular the mask on an edge common to two read rows is exactly the same bit at both ends. Flipping just that shared bit in a point can change both parities together. Treating the two rows as independent in this case would give the wrong bound.

## A local count for a selected port

Pad a smaller scope to two distinct source vertices. For one port order its two read rows, putting their possible common edge first. Let $X$ consist of all compatible pairs of tuples, and $`m=|X|`$. Write $R$ for the set of local patterns occurring when this port is selected. Its selection mass at pattern $z$ is $`p_z`$ under uniform $x$, with $`0\lt p_z\le 1/m`$ on $R$. Write $`p=\sum_{z\in R}p_z`$. The same pattern set $X$ describes the two local masks $`(a,b)`$.

A test consists of a local mask and one of the two rows to flip, with mask weight at least two **at the row flipped**. There are $`T=11m/16`$ tests per endpoint. At $`z=(s,t)\in R`$, an alternative pattern $`z'=(s',t')\in R`$ resolves a test if

```math
\big(a\cdot(s+s'),\, b\cdot(t+t')\big)
```

is the unit vector of that flip. Indeed the two point tuples of $`z'`$ are then both enabled in the test word. They already suffice to turn on this port by locality and monotonicity. This argument needs no choice of witness consistent across different tests.

Let $`c_R(z)`$ count the tests unresolved by any such alternative. It is an upper bound on the number of local rejections. In expectation, after division by $`11/16`$, this port contributes at most

```math
L=\sum_{z\in R}p_z\frac{c_R(z)}T .
```

### Finite inequality and how to audit it

For $`S\subseteq X`$ with $`50 c_S(z)\gt33T`$ at every $`z\in S`$, the finite check gives

```math
\sum_{z\in S}(50 c_S(z)-33T)\le 17T\,m/16 . \qquad (1)
```

Equality requires all the patterns with one specified tuple at one fixed row, and the other tuple arbitrary subject to compatibility. Call such a set a fiber. For a fiber $`c_S(z)=T`$. No alternative can change the fixed row. At the other row, every eligible mask uses a private coordinate, so all its flips are resolved.

Here is the exhaustive algorithm in [pairs.cpp](pairs.cpp). No floating point or external solver is used.

1. For each local difference, tabulate the tests it fails to resolve. Intersect the tables of all differences from a center to compute that center's count. The code checks that the index numbering respects XOR.
2. Translate to include zero, preserving all differences. For sets with two or more points choose a pair whose difference has minimum type in the set and translate one of them to zero. The type records the sorted two weights and, when shared, the common bit. This determines an orbit under swaps of the two rows and independent permutations of private coordinates. The masks permute in the same way and eligibility is preserved. One representative of the other point per type therefore suffices.
3. Enumerate further points in decreasing index order, ignoring the fixed initial pair. Disallow any smaller difference type. Discard an extension as soon as some center fails the strict threshold in (1). Adding points can only decrease the old counts. Thus an extension discarded at a node cannot occur deeper under it. The explicit depth guard aborts on overflow. It is never used to truncate the search.
4. At every retained set check (1), including the singleton. The empty set is strict. On equality check the cardinality and that one of the rows is identically zero in the translated set. This tests the whole fiber, not only its cardinality.

| Shared edge | $m$ | $T$ | Visited sets including symmetry repeats | Equality visits | Largest retained size |
|---|---:|---:|---:|---:|---:|
| Yes | 128 | 88 | 75,286 | 1 | 16 |
| No | 256 | 176 | 4,341,260 | 1 | 16 |

Passing any argument to the binary disables the type and permutation pruning. This second pass visited 588,625 shared and 33,517,120 disjoint translated sets, with just the two fibers through zero attaining equality in each case. All maximum sums by size agreed. Both passes use the same mask counting and threshold pruning.

The printed maximum sums at size eight in the first case and sixteen in the second are 704 and 2816. A useful adverse test is $`S=\{(0,0),(1,1)\}`$ with the 1 denoting just the shared coordinate. Both centers leave **all** tests unresolved, so the sum is 352 in the first case at size two. A pointwise estimate ignoring averaging over the port or the shared coordinate can fail.

### Pass to arbitrary selection probabilities

Retain $`S=\{z\in R:50c_R(z)\gt33T\}`$. Each retained count can only increase when recomputed on $S$. Discard the nonpositive excesses and apply the mass bound and (1) to get

```math
50L-33p
\le\frac{1}{mT}\sum_{z\in S}(50c_S(z)-33T)
\le \frac{17}{16}. \qquad (2)
```

Equality requires $S$ to be a fiber, each retained mass $`1/m`$ and no increase on restriction. There can be no extra pattern in $`R\setminus S`$. Suppose its first tuple differs from the fixed one. Choose an eligible mask detecting the difference, possible since the masks of weights two and three span the four coordinates. At the other row choose a mask compatible with the possible shared bit and containing a private bit. Pick the fiber member whose second tuple agrees in that parity with the extra pattern. The extra pattern now resolves a first-row flip at that center, reducing its count strictly. The other orientation is symmetric. Hence on equality selection is **exactly the event of one source tuple**, of probability $`1/16`$, on every coherent assignment.

## Sum over the physical ports

Over all target ports the selection masses sum to $V$. The normalized demand is $v$. There are $`16V`$ ports, so

```math
v\le\sum L\le\frac{33}{50} V+\frac{17}{50\cdot16}\,16V=V .
```

At $`V=v`$ equality holds at every port. Moreover each source tuple occurs among the resulting labels. On a point containing it the eligible flips at that vertex have to be blocked. A selected fiber for a different vertex resolves all these flips whenever its scope even includes the flipped vertex. Thus a selected fiber must use the given tuple. The $`16v`$ labels are consequently used exactly once.

Apply the [earlier embedding argument](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/rigidity.md#embed-the-fully-marked-rows) to **selected** labels. For adjacent target rows only 128 compatible pairs can occur. Each pair of distinct source labels has probability at most $`1/128`$, with probability $`1/256`$ for nonadjacent source vertices. The compatible pairs have total probability one and each saturates the bound. All incompatible pairs have probability zero. Across these rows any represented source vertices are equal or adjacent. Every collection of $j$ target rows has $`16j`$ labels, representing at least $j$ vertices. [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26) selects distinct representatives. This embeds $H$ in $G$, and the identical edge counts force isomorphism. An isomorphism conversely permits a permutation of ports with odd charges reconciled by offsets.

**Scope.** The conclusion concerns selected labels. It does not identify output values on gap words or require every unselected port to vanish. The proof applies to arbitrary monotone functions on the indicated rows even when computed by one shared circuit. A port reading three or more rows need not satisfy (1). No lower bound on arbitrary preprocessing follows from (1) alone.

[Count.lean](Count.lean) checks weighted clipping, the equality implication for retained terms and the global sum conditional on the stated arithmetic hypotheses. Use integer masses, rescaling the 88-test counts by two to a common $`T=176`$. The earlier [Hall formalization](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/Rigidity.lean) checks the last selection from the adjacency condition. Neither Lean file verifies the enumeration or the full proof.
