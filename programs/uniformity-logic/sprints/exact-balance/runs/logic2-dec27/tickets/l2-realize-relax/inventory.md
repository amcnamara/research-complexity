# An impossible histogram made from genuine balls

REALIZE · [clock residues](residues.md) · [rounding lemma](Bundles.lean) · [tests](inventory.py)

The projection argument says that a test passes. Here one can give specific integer counts, including their support, and locate a real inventory of which they are a submultiset.

Fix the [one-exception profile](https://github.com/amcnamara/research-complexity/blob/9cc336398f368b23c8dfb307558b8d3d1aaa77ef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/clock.md) for the published clock. Let $R$ be any fixed radius at least its radius. Count each unmarked rooted induced closed $R$-ball exactly in one finite simple graph of maximum degree three. There are no outside degrees at its boundary. Smaller radii are obtained by summing types over truncations. This is [LOCAL's full histogram convention](https://github.com/amcnamara/research-complexity/blob/ffd4e12cc5978e57a0695355a13ec0215f432408/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local/radius.md).

Let $F$ be any **ordinary fixed Presburger** condition in the histogram, its positive total size and finitely many integer auxiliaries. Include the profile, with exactly one fork. A finite conjunction of tests is allowed. Require that every genuine histogram of this profile admits suitable auxiliaries. This assumption is stronger than retaining some tuple at each yes size. No external index, time or side is supplied in this note.

**Conclusion.** Fix any integer cap $`t\ge1`$. For every sufficiently large scheduled rejection of size $n$, there is a passing histogram $h$ of total $n$ and a genuine histogram $H$ at a larger accepted size $N$ such that

```math
 0\le h\le H,\qquad \min(h,t)=\min(H,t),\qquad
 \left\|h-\frac nN H\right\|_1\le C.
```

Here the cap and comparison are componentwise, and the constant depends only on the fixed test, profile, radius and cap. Thus every proposed type occurs in the actual graph, all rare counts below the cap agree exactly, and the normalized histograms differ by at most $`C/n`$. The capped equalities also hold after any grouping of types, including truncation. Nevertheless **no graph realizes $h$**, since it would meet the profile at a rejecting size. The comparison selects roots. It makes no assertion that taking their induced subgraph retains those balls.

## A transfer lemma for semilinear sets

Project out the auxiliaries and substitute the sum of the entries for size. By [Ginsburg and Spanier, Theorem 1.3](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-s.pdf#page=5) the passing set is an effective finite union of linear sets. For nonnegative vectors write $`|v|`$ for coordinate sum. Discard zero generators. Take $p$ to be a positive common multiple of the masses of **all** remaining generators over the union, using one for the empty list. Consider the component and representation of a passed vector

```math
 H=b+\sum_{i=1}^s z_i v_i,\qquad z_i\in\mathbb N,\qquad N=|H|.
```

Put $`w_i=p/|v_i|`$. Reserve $`\min(z_i,t)`$ copies of each generator and split all other copies into bundles of $`w_i`$, putting the leftover copies in the reserve. Write $a$ for the base plus reserves, $`A=|a|`$, $`u_i=w_i v_i`$ for a bundle, $`m_i`$ for the number of such bundles and $`M=\sum_i m_i`$. Then

```math
 H=a+\sum_i m_i u_i,\qquad |u_i|=p,\qquad
 A\le |b|+(t+1)sp,\qquad N=A+pM .
```

Let $B$ be the maximum of the displayed bound for $A$ across components. Take $`N,n\gt B`$ with $`n\equiv N\bmod p`$. Then $`M\gt0`$ and $`k=(n-A)/p`$ is a positive integer. Any choice of $k$ bundles using only directions with $`m_i\gt0`$ gives a vector of total $n$ in the component after adding $a$. Any coordinate affected by changing a bundle already has at least $t$ units in the reserve. This proves cap preservation.

**Increasing.** If $`n\ge N`$, add $`k-M`$ bundles of any used direction. The coordinate change is nonnegative. In particular, starting from one stored vector per residue gives an explicit affine formula for every later target in that residue.

**Decreasing.** If $`n\le N`$, select $`0\le y_i\le m_i`$ summing to $k$ with $`|y_i-(k/M)m_i|\lt1`$. Start with carry zero. At each entry divide $`k m_i`$ plus carry by $M$, retain the quotient and pass on the remainder. The incoming and outgoing remainders lie from zero to $`M-1`$, giving both the error bound and the upper bound on the quotient. Summing the divisions shows that the last remainder is zero and the quotients sum to $k$. This is [`Inventory.thin`](Bundles.lean). For $`h=a+\sum_i y_i u_i`$ put $`\lambda=n/N`$. Then

```math
 \begin{aligned}
 \|h-\lambda H\|_1
 &\le (1-\lambda) A + sp + pM\left|\frac kM-\lambda\right|\\[0pt]
 &=2(1-\lambda)A+sp\le 2B+sp .
 \end{aligned}
```

Indeed $`pk=n-A`$ and $`pM=N-A`$. Maximize over components to obtain $C$. The coordinate change is nonpositive. In either direction $`\|h-H\|_1=|n-N|`$, the least possible for those totals. The argument works for every sufficiently large passed vector, however its representation was obtained.

## Finding the real inventory

For a target word of length $b$ choose the first strictly greater even length $`20+2m`$ with $`2^m\ge p`$. Use the [consecutive accepting block](residues.md) at that length. If $J$ is its first index, use the payload with value $`(j-J)\bmod p`$, padded to $m$ bits. Its index $`j'`$ is greater than $j$ and congruent to it. Consequently $`N=S(j')\gt n=S(j)`$ with matching residues. For all large $b$ the length increase is at most two, so $`j'/j\lt8`$ and $`N/n\le 8^{2d}`$ for the fixed timer exponent $d$. Every true inventory at that larger size passes by hypothesis. Apply the decreasing transfer. If only some tuple per yes size is retained, the same lemma transfers that tuple but provides no genuine comparison graph unless it was itself realizable.

One can recover auxiliaries by any effective Presburger witness procedure after constructing $h$. Alternatively split signed variables into nonnegative parts and keep the joint tuple in the linear sets. Measure mass on histogram coordinates alone, leaving all zero-mass directions fixed. The proof and error bound then apply to the histogram coordinates. Positive-mass directions and a decomposition of a supplied tuple are finite data. A direct search for the decomposition after projecting auxiliaries uses at most $`(N+1)^s`$ coefficient vectors per component, since each nonzero generator contributes at least one unit.

For a simpler uniform construction with no comparison graph as input, precompute a finite accepting block beyond $B$ covering every index residue. For each represented size residue keep a genuine histogram with a decomposition and one used bundle. The graphs exist under the premise, so finite enumeration of simple subcubic graphs at these **fixed** sizes suffices. Use the increasing transfer from the selected stored anchor for all later queries. This yields a specific false histogram at each sufficiently large rejection without deciding whether the query rejects. With fixed data, evaluation of the affine formula takes polynomial bit time in the binary size. Precomputation can be enormous. The stronger decreasing comparison above requires a larger genuine inventory, whose construction was not charged to this evaluation.

## A nearby comparison within one complete image

Use the fixed binary language that accepts inputs ending in zero, rejects those ending in `01`, and on suffix `11` applies the universal test to the preceding word. Reject any remaining short cases. Appending `11` proves completeness with linear output length. Fix the normalized machine for it and the [CLOCK allowance](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) $`a=K(m+1)`$ for payload length $m$. Write $`p=2^v u`$ with $u$ odd. Take $`a\ge v`$ and $`2^m\ge2u`$.

Every rejecting payload $x$ is odd. One of $`x+u,x-u`$ is in range and even, hence accepts. Denote it by $z$. The index difference is $`2^a u`$ in absolute value, divisible by $p$. Since the description and frame lengths are unchanged, both indices are at least $`2^{2m+a}`$. The relative difference is at most $`u\,2^{-2m}`$. The size polynomial has nonnegative coefficients and degree $2d$, so the ratio of larger to smaller size is at most $`(1+u\,2^{-2m})^{2d}`$.

Thus from **every** genuine histogram at the neighbor of size $N$ we obtain one at the rejecting query of size $n$ that passes $F$ with the same capped counts and

```math
 \left\|\frac{h}{n}-\frac{H}{N}\right\|_1
 \le \frac{2|n-N|}{n}=O(2^{-2m}).
```

Use increasing or decreasing transfer according to the sign. Only soundness on this image is needed here. The same comparison works for the easy language of words ending in zero. Proximity of these integer inventories gives no lower bound against arbitrary size decisions.

## Checks and limits

[The replay](inventory.py) checks 14,256 roundings, 10,724 transfers with different masses, zeros and caps, and 29,944 odd payloads with even neighbors. A toy radius-three example starts with one isolate, three four-cycles and two six-cycles. Require one isolate and allow arbitrary counts of the two cycle types. The transfer to order 16 gives counts $`(1,7,8)`$. Even matching all the directed ports along cycles of lengths seven and eight would miss the forced components. No order-16 graph with exactly one isolate and all other vertices in those even cycles exists. This example illustrates the arithmetic with an elementary filter. The compiler claim is a hand argument, without an enumerated compiler graph.

Lean 4.19.0, standard library only, verifies the simultaneous subcounts, total and strict rounding inequalities at trust zero. The axiom report for `Inventory.thin` lists `propext` and `Quot.sound`. The semilinear representation, bundle construction, norm estimates and graph transfer are outside that formal lemma.
