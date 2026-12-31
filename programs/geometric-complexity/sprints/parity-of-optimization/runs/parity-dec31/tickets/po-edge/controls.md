# Which true walls does the given comparison meet?

Author evidence for [signed](../../../../../../OBLIGATIONS.md). The [brief](../../../../SPRINT.md) and [gate rule](../../../../TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change) are pinned at `c691460ccd4b460f8770211cf61912e67aab2ca0`. Prices are signed. The graph and the order of its physical gates are fixed before all tests.

## The singleton comparison

Write $`p(x)`$ for the singles and pair products of a binary word, in dimension $`D=n(n+1)/2`$, with the first singleton first. A pair wall means that exactly those two words tie for the best score. On a relatively open part of such a wall consider

```math
 g(w)=\max\left(w_1,\sum_{j=2}^D\max(0,w_j)\right).
```

**Exactly $`2^{n-1}`$ distinct pair walls admit a unit change at this maximum.** This counts a wall if it contains a relatively open patch with the change. Take an empty sum to be zero.

For necessity, away from the coordinate zeros in the sum the slopes are $`e_1`$ and the indicator of the positive coordinates in the sum. Their difference must be parallel to the word difference, so bit one changes. This also rules out a patch on a coordinate zero of the sum. Indeed, the equality defining the maximum on any closed sign chamber has coefficient one on $`w_1`$, hence meets each such zero in codimension two. Orient from the word $x$ with first bit one to $y$ with first bit zero. Since the difference on the first coordinate is $-1$, the two differences coincide. All other changes must be nonnegative. Coordinate $`1i`$ changes by $`-x_i`$, forcing all other bits of $x$ to vanish.

Conversely take $`x=e_1`$ in word space, and any $y$ missing bit one. Let $T$ be the support of $`p(y)`$ and $`k=|T|`$. Give the first singleton price $k$, each entry of $T$ price one, and all remaining entries price $`-(k+1)`$. Words missing bit one can attain $k$ only by taking exactly $T$. A word containing bit one and any other bit incurs a pair penalty of at least $`k+1`$, exceeding all available gains. Thus the two designated scores are $k$ and all other scores are strictly smaller. This includes $`y=0`$. The strict inequalities and signs persist on a relatively open patch of the tie hyperplane. The children are points there, so the primitive jump has length one.

In any supplied valid graph with output $F$, the harmless addition $`F+(g+g)`$ preserves all integer residues. Order the copy of $g$ first. Both edges of the doubling sum are reached, and the same maximum is the earliest reached odd change on all the patches above. There are only $`O(D)`$ added gates. **This test alone allows cancellation modulo two.** It cannot answer a demand that the gate be necessary for the odd output jump, or that it work throughout every wall.

## The invisible terms defeat an inside-set inference

Add $`\sum_j\max(0,w_j,2w_j)`$. Every formal base term acquires the whole discrete box $`\{0,1,2\}^D`$ of offsets, including every residue. The function added is even on integer prices. The problem for [Jukna's inside-set criterion, Theorem A](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html) is a second decomposition **in the full term set** of the sum of two visible terms.

Choose all other prices strictly negative and the first singleton near zero. The two winning words on opposite sides are zero and the first singleton. At a generic crossing the unpadded slopes are $a$ and $`a+\ell e_1`$ with $`\ell`$ a positive odd integer. Indeed the common wall forces this direction, convexity fixes the sign, and subtracting the parity conditions at deep integer points one coordinate apart in either cone fixes the two residues. The visible padded slopes and their alternative formal decomposition satisfy

```math
 a+(a+(\ell+2)e_1)=(a+e_1)+(a+(\ell+1)e_1).
```

The two terms on the right use the middle offset. Even keeping just the visible representatives for this pair fails the inside test against the supplied expansion. This says nothing about the largest possible subset or the cost of a different expansion.

## Matching has the same problem

On the complete bipartite graph with $m$ rows and $m$ columns, $`m\ge 2`$, compare the sum of diagonal prices with the sum of positive parts of the off-diagonal prices. Give price one to the diagonal and the edges of a single $m$-cycle permutation, and minus one elsewhere. The union is one alternating cycle. Taking either edge at any vertex forces the rest of the matching, so only these two matchings have score $m$. The children of the comparison are points with just the two indicator slopes. As before the tie persists on a relatively open patch and is primitive. Their difference modulo two identifies the cycle by deleting the diagonal. The same gate therefore sees $`(m-1)!`$ distinct requests with $`O(m^2)`$ gates below it. It too can be reached via a doubled addition.

For comparison, [Kolman, Koreček and Tiwary v1, Corollary 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) (13 December 2026, external preprint V3) supplies polynomial signed circuits for assignment on real prices. The [published pair identity](../../../../TRANSFER.md#1-the-two-algorithmic-implications) would then give polynomial parity cost. [Hertrich and Stargalla v1, Theorem 1.1](https://arxiv.org/pdf/2607.11540v1#page=3) (14 July 2026, external preprint) charges exponentially many additions for **exact** Birkhoff support even with free positive scalar gates. Neither preprint enters the wall tests. A proof that only uses many distinct requested directions, local activation and reach would face this matching control too.

## Verification and attribution

The [earlier running-maximum example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/chain.md) at the same pin already has exponentially many true directions for a different scalar. The prescribed comparison and padding come from the brief. The exact intersection with the correlation walls and the alternating-cycle comparison above are author deductions. No independent verdict or priority claim.

Run `python3 -B programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-edge/controls.py` from the repository root. It checks the orientation criterion and every strict third-word inequality at the stated prices for $`1\le n\le 8`$, every full cycle against all permutations for $`2\le m\le 7`$, and the padding identity for 16 odd gaps. These finite certificates do not test a general graph.
