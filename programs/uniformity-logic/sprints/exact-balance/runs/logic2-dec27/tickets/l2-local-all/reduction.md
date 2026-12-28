# All rank-five votes reduce to three remaining profiles

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [profile calculation](profiles.py) · [examples](pieces.py) · candidate

Use one finite simple uncoloured subcubic graph of positive order, girth at least seven, with no leaves and with isolates permitted. A fixed ordinary two-variable first-order sentence of quantifier rank at most five votes once per singleton, with equality and adjacency. The exact-half spectrum asks for existence at the prescribed order. The class restrictions apply to the output as well.

## The profile

Use the isolate count truncated at three and at least 47 live vertices. An isolated mark gives a single vote in its stratum. For a live mark $r$ write $`A,B,C,D`$ for the first four exact distance layers. All paths outward through layer three form a tree, with possible additional edges **within** $C$. More precisely every nonbacktracking path of length at most three is shortest and unique to its endpoint. Every point through layer two has children, with at least two children of the root.

Attach one letter to each point of $C$, according to its lateral edges to other points of $C$ and its outward edges to $D$.

| Letter | Lateral | Outward | Misses another point of $C$ |
|---|---|---|---|
| $N$ | No | Yes | Yes |
| $P$ | Yes | No | Yes |
| $Q$ | Yes | Yes | Yes |
| $p$ | Yes | No | No |
| $q$ | Yes | Yes | No |

Attach one letter to each point of $D$.

| Letter | Adjacent to all of $C$ | All neighbours in $C$ |
|---|---|---|
| $G$ | No | No |
| $S$ | No | Yes |
| $U$ | Yes | No |
| $V$ | Yes | Yes |

The profile consists of the **two sets** of letters, in that order. In the code `NP-GS` means $`(\{N,P\},\{G,S\})`$. A trailing dash means that $D$ is empty.

**Exactness.** In the [rank-five support theorem](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/votes.md#last-quantification-inside-the-vote), the level-three types here are precisely the layers through $C$, the farther live points and the unmarked isolates if present. To see uniformity, every member of $A$ touches and misses $B$, every member of $B$ touches and misses $A$, and each point in $C$ has one parent, misses another member of $B$ and has a further neighbour. Both $A$ and $B$ are independent of cardinality at least two. The exterior populations in the earlier rounds supply all required distinct non-neighbours. At the next round every point of $B$ touches and misses $C$ because a child in another first branch exists. The only varying coordinates at $C$ and $D$ are the two displayed sets, including the self exclusion at $C$. A live point farther away is guaranteed by the radius-four bound of 46. The recursions using neighbour and distinct non-neighbour supports therefore determine all rank-five votes, and each letter in its layer is itself detectable. For small live order a balanced graph has at most 92 sites since all isolates agree.

A profile is called ordinary **in the following table** if no lower-case letter, $U$ or $V$ occurs and $G$ is present. This is just terminology for these twelve possibilities, all using ordinary quantifiers. Since some third-layer point leads to $D$, the first set contains $N$ or $Q$. There are six choices, each with or without $S$.

## Nine strict majorities

Write $`J(n;t)`$ for an $n$-cycle with a periodic matching. Site $v$ takes the offset $`t_{v\bmod |t|}`$ modulo $n$, with zero meaning unmatched. The nonzero offsets below are reciprocal. For $Z$ use seven centres and three rings on the residues modulo seven with steps one, two and three. Join each centre to the corresponding site on every ring.

| Profile | Component | Sites of that profile | Other sites |
|---|---|---:|---|
| `N-G` | nine-cycle | 9 | none |
| `N-GS` | $`J(24;7,-7,0)`$ | 24 | none |
| `NP-G` | $`J(28;6,0,0,0,0,0,-6)`$ | 16 | 8 `NPQ-G` and 4 `q-G` |
| `NQ-G` | $`J(40;14,6,-14,-6)`$ | 40 | none |
| `NQ-GS` | $`J(36;18,7,-7)`$ | 24 | 12 `NPQ-G` |
| `NPQ-G` | $`J(30;15,10,-10)`$ | 30 | none |
| `NPQ-GS` | $`J(21;7,-7,0)`$ | 14 | 7 `NQ-GS` |
| `PQ-G` | $`J(25;11,-11,0,6,-6)`$ | 20 | 5 `Q-G` |
| `Q-G` | $Z$ | 28 | none |

These are finite incidence claims. Compute successive neighbour unions excluding already reached vertices, then test the displayed definitions. [The replay](pieces.py) compares with the full four rounds of ordinary type refinement in a common dictionary per isolate stratum. All sites in each row use the same graph. As an adverse test, the cubic graph $`J(24;12,7,-7)`$ has 16 `PQ-S` and 8 `PQ-G`. Repeated seven-cycles can leave all fourth-layer contacts saturated. On the seven-cycle the profile is `p-` everywhere, on the eight-cycle `N-V` everywhere. The [earlier two-bit construction](https://github.com/amcnamara/research-complexity/blob/ce3983378cf8201ba90939c1cb684571376d2a02/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-pair/pair.md) alone neither prices these distinctions nor guarantees girth seven for its pieces.

## A strict majority at the prescribed order

Fix one stratum. Give `N-G` score $+1$ and the other answer score $-1$, independently of which is truth. All live profiles are evaluated at the fixed environment, padding components externally with long cycles when needed. If any other row of the table has negative answer, one of the displayed components has negative total. The following argument works with **any** exhibited negative component. It adapts the [unrestricted residue argument](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/balance.md#the-common-answer-and-a-bounded-strict-majority) to a class where plain edge insertion and restriction to balls can violate the hypotheses.

For a live graph let $w$ be the number of negative sites. Its attainable values have a computable gcd $g$. In fact use only live graphs through order

```math
 T=28\cdot 2(3\cdot2^8-2)+18.
```

Cut an edge and attach a separate fresh nine-cycle to each endpoint by a single bridge. Degrees of old vertices stay fixed and all new cycles meet the girth requirement. Do this once for every original edge. At the end each original vertex is in a separate component of order at most 28.

For any single cut the change in $w$ is a difference of two counts on graphs of order at most $T$. Keep the union of the two closed radius-eight balls at the endpoints **before** cutting. Take its induced graph, filling every edge leaving it with a separate nine-cycle attached by a bridge at the retained end. This restores all degrees and respects girth. Make the same cut in this small graph. On either side only old vertices within four of the endpoint set and the new cycles can contribute to the difference. Distance to the endpoint set is unchanged by deleting the edge. The old vertices in range see all their paths through length four and the relevant degrees on both sides. The new cycles have the same local views as in the original cut. Fillers at the outer boundary are out of range. At most three fillers are needed per retained vertex, giving the displayed bound. Telescoping the changes proves divisibility by $g$ for every live graph. The reverse gcd divisibility follows by inclusion.

For zero, one or two isolates keep the specified number $i$. For the last stratum use three unless isolates score negatively, in which case half isolates and half sites on long cycles already work at all sufficiently large even orders. Write $j$ for the number of negative isolates in the remaining cases. For even $n$ the target is $`z=n/2-j`$ negative live sites. Necessarily $`g\mid z`$ on large accepted orders in this stratum. Suppose the exhibited component has order $m$ and $b$ negative sites with $`2b\gt m`$. Sums of small counts modulo $b$ form a subgroup of the finite cyclic group, precisely the multiples of $g$ since $`g\mid b`$. Compute a finite correction list per such residue with order $c$ and count $v$. Use the list and $`(z-v)/b`$ copies of the exhibited component. The remaining order

```math
 n-i-c-m(z-v)/b
```

has positive slope, hence is at least nine beyond a computable threshold where $`z\ge v`$ as well. Fill it with cycles of orders nine through seventeen, all scoring positively. This realizes the required exact half inside the class. Keep smaller witnesses as they stand. The argument works independently per stratum. It does not require a negative component when the table is constant.

## Removing all exceptional profiles from the projection problem

Here and below keep old components of order at most 46 unchanged. On any larger component, absence of $G$ implies a full fourth-layer contact. Otherwise every point of $D$ has all neighbours in $C$, leaving the component inside the four-ball. A full contact can touch at most one point of $C$ per first branch, since two in one branch would give a cycle of length at most six. Similarly any point of $C$ has no lateral neighbour in its own branch and at most one in each other branch. Thus a lower-case letter or a full contact requires **exactly one** point of $C$ per first branch. This is precisely the case that all members of $A$ and $B$ have degree two.

Protect every comparison at such a centre. One simultaneous construction works. Contract the internal degree-two vertices of each path between consecutive cubic sites into an endpoint when there are at most eight internal vertices. A path returning to the same cubic site is allowed. Leave longer paths alone. Use disjoint fibres consisting of a cubic site and the paths assigned there, each of size at most 25. Degree-two cycle components of order above 46 can simply be left alone. Suppress loops and merge parallel edges on the quotient, which remains subcubic. Every simple seven-cycle with at least two degree-two vertices and every simple eight-cycle with at least three of them now has length at most five. Indeed on a cycle containing a cubic vertex all its degree-two runs contract, and purely degree-two cycles this short were kept separately.

Apply the [projection through length five](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md#2-a-projection-cancelling-every-short-closed-walk) on the quotient, as [reviewed](https://github.com/amcnamara/research-complexity/blob/b5d381bc729e2b9fc3b5ae061b3640adac6a6442/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-balls/review.md). Restore the original slots with their port instructions and temporary distance-eight colours as in the [depth-eight construction](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/replacement.md#simultaneous-bounded-replacement-conditional-criterion). The bounds on multigraph degree, edge word length $L$, slots $`B_0`$ per block and number $a$ of blocks per balanced group are computable constants. Every return with cancelling image still returns. No new return through eight arises, because the walk sees the original terminal colour and distinct old vertices within eight had distinct colours. This preserves simplicity and the girth bound. Degrees and isolates are preserved.

At the indicated centres each lateral edge or collision at distance four uses a cycle through two first branches, with at least the four internal degree-two vertices in $A,B$. Thus every such comparison cancels. The degree tree to depth three and all incidences from $C$ are consequently unchanged there, including equality of the outer endpoints. No site can acquire the one-point-per-branch property because the degree trees are preserved. At a remaining old site, $G$ persists. Indeed the incidence to a generic fourth-layer point still leads to layer four by no new returns, and its new set of incoming ports is a subset of its old one. It still misses a member of $C$ and has a spare edge. Hence only transitions **within the twelve profiles** remain. The construction is performed once, before looking at any particular mark.

## First uncovered cases

If the answers are constant on all twelve profiles in every stratum still in question, this gives a bounded-component witness in the class at every accepted order. Enumerate the allowed connected pieces up to the bound, take nonnegative multiplicities, include the isolates in their actual number, impose the live threshold and stratum, the prescribed positive order and exact half. This is effective unary Presburger arithmetic. The bounded small-live exceptions, together with the threshold and congruences in the strict-majority case, give effective ultimate periodicity.

The only table entries still lacking a price by this argument are

```math
 \texttt{NP-GS},\qquad \texttt{PQ-GS},\qquad \texttt{Q-GS}.
```

All three occur. The [controls](pieces.py) give 10 of 35, 4 of 28 and 4 of 32 respectively. These proportions give no upper bound. On cubic live graphs `NP-GS` cannot occur. Its lateral vertices would all have lateral degree two, so would form cycles. On a lateral cycle the three first branches repeat in order because two lateral neighbours cannot be in the same branch. A proper nonempty subset of twelve sites would then have to form a nine-cycle. Each of the three sites of one branch there is separated from the other two by three lateral steps. Two have the same parent, giving a five-cycle, impossible. The other two profiles require every outward three-step path to lie on a seven-cycle as well as a fourth-layer saturation.

Run `python3 -B pieces.py`. The displayed majority rows, all three residual profiles, tiny layers and the mixed versus all-saturated control are compared at 2,333 marks for isolate counts zero, one, two, three and six. The finite test does not settle how densely the residual profiles can interact.
