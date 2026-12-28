# Charging damaged cells in the one-isolate compiler

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate · [replay](deficits.py) · [Lean](Penalty.lean)

Use the [one-isolate square sentence](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) for a fixed one-sided blank machine, with the original product alphabet of size $q$ and $`c=3+8(q+11)`$. Its two cell successors must commute. For positive even $n$, on the **same** simple undirected subcubic graph $G$ on $[n]$ vary the singleton over every vertex. Let $`b_G`$ be its number of yes votes, $`\delta=|n/2-b_G|`$ and

```math
 M_\delta=\frac1{n!}\#\{G: |n/2-b_G|=\delta\},
 \qquad Z_n(h)=\sum_{\delta=0}^{n/2} M_\delta 2^{-h\delta}.
 \qquad (1)
```

There is no restriction on joins, components, guessed cells, isolates or defects. All logs are binary unless indicated. Write $`\ell(u)=\lceil\log_2(u+1)\rceil`$ for integer bit length and $`U=\lceil\sqrt n\rceil`$. A sufficient integer penalty for $`Z_n(h)-M_0\le1/8`$ is

```math
 h=4+6U+32\ell(n)+\left\lceil\frac{\ell(q)n}{2c-1}\right\rceil .
 \qquad (2)
```

In particular the order is at most linear. This also holds for the [changed digit rule](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/canonical.md). Below we give a counting bound that admits improvements by restricting the letters.

## From votes to partial permutations

Assume the [guards and checks](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md), including the tests at both orders of the two forward steps. If a guard fails no one votes. Otherwise there are $`j\ge1`$ isolates and at least three nonisolates. Use the [disjointness before balance](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#disjointness-before-assuming-balance) of the cells passing the structural test with checked neighbours. They are defined on this graph without assuming any successful vote. Let

* $m$ count these checked cells, with $a$ corners among them,
* $r$ count nonisolates outside them,
* $d$ count eligible tail sites not voting, and $t$ cells with **no** vote.

There are $c$ off-tail positions per cell and $c$ tail sites except for $c-1$ at a corner. Only the tails and the possible unique isolate can vote. Thus

```math
 n=2cm-a+r+j,\qquad b_G=cm-a-d+\mathbf 1_{j=1},
 \qquad 2\delta=a+r+j+2d-2\mathbf 1_{j=1}.
 \qquad (3)
```

Indeed the last expression is at least $-1$ and is even, so the signed deficit is nonnegative. For $`\delta\ge1`$ we have $`(c-1)t\le d\le\delta`$, $`a+t\le3\delta`$ and $`r\le3\delta`$. The guards-fail case will be counted separately.

Index the checked cells temporarily from one through $m$. Each voting cell certifies a checked neighbour at each of its four tips and the required checked destinations at every prefix of the rule's walks. Keep those joins, including the traversals from intermediate cells, in two tables for the horizontal and vertical forward maps. A reversed traversal specifies the forward entry in the opposite direction. All these entries are consistent partial injections. Each used tip has exactly one outside neighbour, each checked reverse tip agrees, and cells sharing a position are identical. This argument does not require undecoded tip partners elsewhere to be checked.

Complete each partial injection to a permutation by any pairing of the unused sources and targets, obtaining $`H,V`$. For every voting cell $x$ we know

```math
 H V x=V H x .
```

It matters that the verified second steps too were kept. Completions preserve all the walks used to check a voting cell, even if they pass through a cell without a vote. The letters and flags obey the local rule there. On the $t$ cells without a vote impose no rule. Record the **actual** outside neighbour of each of their four tips separately, overriding invented entries in the completion. Thus a bad join, a broken seam or a tip leading to junk cannot require an arbitrary new permutation on the other $m-t$ cells.

## The permutation factor

The number of ordered permutation pairs on $m$ points with at most $t$ commutation failures is at most

```math
 m!\,p(m)(m+1)^t,
 \qquad p(m)=\text{number of partitions of }m.
 \qquad (4)
```

Take $p(0)=1$. Fix $H$. At most $t$ positions of $`VHV^{-1}`$ differ from $H$, by comparing at $Vx$. Choose a set of $t$ containing the changed positions, and permute the old values there. This gives at most $`\binom mt t!\le(m+1)^t`$ possibilities. For any possible conjugate the permutations $V$ form one coset of the centralizer of $H$, since $`V^{-1}V'`$ commutes with $H$ precisely when $`V,V'`$ give the same conjugate. Summing the centralizer sizes over the elements of one conjugacy class gives $m!$. The cycle types are partitions. This proves (4) without estimating the number of edits needed to make the permutations commute everywhere.

For $`m\ge1`$ take $`x=\exp(-1/\sqrt m)`$. Using natural logarithms in this display, the multiplicities of parts give

```math
 \ln(p(m)x^m)
 \le \sum_{i\ge1}-\ln(1-x^i)
 =\sum_{k\ge1}\frac{1}{k(\exp(k/\sqrt m)-1)}
 \le\sqrt m\sum_{k\ge1}k^{-2}\le2\sqrt m.
```

Consequently $`\log_2 p(m)\le6\sqrt m`$. The bound also holds at zero.

[Moreno and Rivera, v3, Proposition 3.1 and Section 3](https://arxiv.org/pdf/1306.5708v3#page=5) study exactly the Hamming discrepancy of these products, including the centralizer at zero and impossibility at one and two. See also the [journal version](https://doi.org/10.1186/s40064-016-3638-7). [Arzhantseva and Păunescu](https://arxiv.org/pdf/1410.2626#page=1) prove stability. The estimate used here counts presentations directly. The remaining factors below concern the actual uncoloured graph.

## Labels and letter cost

Suppose $`F(n,\delta)`$ upper bounds the log of the number of possible complete letter assignments for fixed parameters, completed permutations, and specified sets of corner and voteless cells. Require $`F\ge0`$ and assume all other cells satisfy the walk rule. Then

```math
 M_\delta \le
 2^{F(n,\delta)+6U+32\delta\ell(n)}
 \quad (1\le\delta\le n/2).
 \qquad (5)
```

Choose $`m,a,r,j,d,t`$ in at most $`(n+1)^6`$ ways and the two indicated sets in at most $`(n+1)^{a+t}`$. Allow intersections. Use (4) and the letter bound. Assign the $n$ labels in at most $n!$ ways to the ordered cell positions, ordered junk and ordered isolates. Letters determine lengths, all internal edges and exactly which four tips are external. On a voting cell use the completed permutations for all four joins. Allow $`(n+1)^{4t+3r}`$ possibilities for the actual partners on the remaining tips and the lists of at most three neighbours of each junk vertex, using zero for padding. Contradictory codes can be discarded. Every code specifies at most one labelled graph.

Conversely each contributing graph has at least $m!$ distinct codes at its parameters from the arbitrary cell indexing alone. Even identical components on disjoint label sets give different assignments to the ordered slots when exchanged. The $m!$ from (4) cancels. Dividing by $n!$ in (1) now leaves at most the partition factor, the letter factor and the remaining exponent

```math
 6+t+(a+t)+(4t+3r)\le23\delta
```

on $n+1$. For guard failures $`\delta=n/2`$ and even listing all neighbour sets costs at most $`(n+1)^{3n}=(n+1)^{6\delta}`$. The slack in 32 covers the sum of both bounds. This proves (5), including the case with no checked cells.

For any $K$ with $`F(n,\delta)\le K\delta`$, taking $`h\ge4+6U+32\ell(n)+K`$ gives

```math
 0\le Z_n(h)-M_0\le \sum_{\delta\ge1}2^{-4\delta}
 =1/15\lt1/8 .
 \qquad (6)
```

Using all $`q^m`$ words and $`(2c-1)m\le n`$ proves (2). This argument uses no width restriction or connectedness assumption.

## What loss one means

With $`\delta=1`$ and guards passing, $`d\le1\lt c-1`$ means every checked cell votes if any exist. If there are cells they form valid permutation systems. Every eligible start in them passes, by the exact checks and tail test. There are no edges to junk. Each such system has a corner by the compiler premise. Thus $d=0$, $`a\ge1`$ and $`r\ne1`$. Equation (3) leaves exactly

* $`j=1,a=1,r=2`$, hence one full square, an isolated edge and the unique isolate,
* $`j=1,a=3,r=0`$, allowing three cut squares and arbitrary legal identifications across cuts.

To see the latter description, measure the steps back to the first encountered $X$ horizontally and $Y$ vertically, counting zero at a flag. They exist in each valid orbit. By commutation and transverse invariance each distance is constant along moves in the other direction. Undoing both distances gives a corner. Conversely, from a corner take coordinates up to but excluding the next flagged column and row. Every resulting point recovers these distances and this very corner. Thus these rectangles partition the system, and counting the sign zeros by rows and by columns makes each a square. The joins across their cuts must still give commuting permutations.

The unrestricted cases without cells or without guards can contribute at loss one only at bounded orders. For the first type and any accepted side $w$, let $`n=2cw^2+2`$. At this size the second type is excluded modulo $2c$. The [original mass identity](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md) then gives exactly

```math
 M_1=\frac{A_w H_{w-1}}{2}.
 \qquad (7)
```

Here $`A_w`$ is the number of admissible digit, multiplier and carry arrays, and $`H_{w-1}`$ counts indexed accepting paths. The factor two is the symmetry of the extra edge. The encoded square is rigid with its corner and directed moves, as in that identity. Since all terms are nonnegative, the required inequality forces $`h\ge 2+\log_2(A_w H_{w-1})`$. The [free-prefix bound (3)](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#an-explicit-lower-bound-without-the-transfer-matrix) gives $`\log_2 A_w\ge 2w+3+(w+1)\lfloor(w+1)/5\rfloor`$. This already precludes a uniformly sublinear penalty for the original universal and even-waiting machines with unbounded accepted sides. It tests nearby orders off the image. A different lower construction is needed on the image itself.

## Checks

[Penalty.lean](Penalty.lean) verifies the damage and unit-loss arithmetic, the change of variable for the commutator, the centralizer fibre criterion and integer report rounding. With `Std` in Lean 4.19 and trust zero the listed axioms are drawn from `propext`, `Classical.choice` and `Quot.sound`. It assumes the parser and inverse hypotheses. It does not enumerate cycle types or prove the graph mass bound.

[deficits.py](deficits.py) checks every permutation pair up to six cells, plus 341,976 completions of partial tables from voting subsets through four cells. On the [pinned graph reader](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/pointed.py) with a seven-letter fixture and $c=147$, the exact losses for an added edge, a four-clique of junk, three isolates, three corners and one failed corner tail were respectively 1, 2, 2, 1 and 146. Breaking an external join or using noncommuting joins left only the isolate voting on 1,176 vertices. These are checks with reduced alphabets. The proofs charge the full product.
