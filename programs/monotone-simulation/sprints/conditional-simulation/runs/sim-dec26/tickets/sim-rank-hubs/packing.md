# Replacement weights with unrestricted edge reuse

**Candidate lemma.** Take a polynomial pool of scores on the $`n=\binom v2`$ native edge bits. A score is a nonnegative weighted sum of increasing Boolean functions, each on at most $r$ raw edges for fixed $`r\ge1`$. There is **no occurrence restriction**, even within a score. This covers an arbitrarily weighted sum of all triangles. The [consequence for rank cuts](chains.md) will use one lemma for every score, before any rank certificates are chosen.

Write a score as $`H(x)=\sum_j w_j g_j(x|_{A_j})`$. Discard zero weights and constants and combine occurrences with identical supports and functions. There are at most $`\sum_{a=1}^r\binom na 2^{2^a}`$ different occurrences afterwards. Write $`V_j`$ for the endpoints of $`A_j`$. Use

```math
d=2r,\quad \xi=1/(16\cdot 3^d),\quad
1\le b\le n^\xi,\quad p=\lfloor n/(32b)\rfloor,\quad
Q_i=(b\lceil\log_2 n\rceil^2)^{3^i}\quad (0\le i\le d).
```

Here $b$ is an integer and may grow with length. We have $`Q_d\le n^{1/16+o(1)}`$. The small exponent keeps the estimates simultaneous. No optimization of it is intended.

## The graph and the assertion

Use the [random construction](plant.md#a-random-graph-with-room-for-cross-edges) with an $`h=\lceil v/2\rceil`$ vertex clique $C$ and initial graph $X$ of weight

```math
W_0=\binom h2+\left\lfloor\frac{n-\binom h2}{3}\right\rfloor .
```

Write $B$ for the edges of $C$ and $P$ for the optional edges. Use only property 1 there, so $`|P|\ge n/12`$ and $C$ is the only $h$-clique in $`X\cup P`$. Before conditioning on the counts, vertex memberships are independent fair bits and edge marks are independent uniform choices of zero, one and optional. Marks on $B$ are overridden by one.

At any $`x=X\cup U`$ with $`U\subseteq P`$ define the decrease at an edge $e$ by

```math
D_e(x)=H(x)-H(x\setminus\{e\}).
```

Sort the edges by nonincreasing decrease. Write $`T_\ell`$ for the $`\ell`$-th value, starting at one. There are constants $`\delta,\gamma\gt0`$ depending only on $r$ with the following property. One can choose this graph together with a family of records $`(S,G)`$ for each score. Each record has at most $`d^2Q_d`$ vertices in $S$ and a set $`G\subseteq P`$ of optional edges. The logarithm of the total number of records plus one is $`o(n/b^2)`$. For every $x$ above, every score and every $`\ell\ge p`$ with $`T_\ell\gt0`$, some record satisfies

```math
|G|\ge \delta\ell,\qquad
H\big((x\setminus\{e\})\cup Y\big)
\ge H(x)-D_e(x)+\gamma T_\ell |Y\cap (G\setminus U)| \qquad (2)
```

for every core edge $`e\in B`$ avoiding $S$ and every $`Y\subseteq P`$. A record may change when the input changes. The sets $G$ are fixed ahead of all such choices. This distinction permits a single bound on how much of every $G$ can be used up over a long sequence.

## Rounding and allocating weight

It suffices to treat polynomially many scales $`\tau`$ per score. For $m$ remaining occurrences take $`w_j2^k`$ for $`0\le k\le\lceil\log_2 m\rceil`$. Every nonzero $`T_\ell`$ is a sum of at most $m$ weights, so some scale satisfies $`\tau\le T_\ell\lt2\tau`$ by using the largest summand. A constant score is vacuous.

For each scale build the following finite tree **before drawing the graph**. A pair $`(f,j)`$, where $`f\in A_j`$, begins with amount $`w_j/\tau`$. Keep a separate account for each possible pivot $f$. This temporarily lets several pivots use the same occurrence. Below we check why actual gains cannot duplicate that occurrence.

At a node of depth $i$, $`0\le i\lt d`$, there is an anchor set $S$ and a prescribed assignment to the edges internal to $S$. Both are empty at the root. Discard pairs with a pivot touching $S$ or for which the restricted feature no longer depends on the pivot. Keep every other positive remaining amount. Allocate amounts $`z_{fj}`$ greedily, in fixed order, from these pairs up to the following capacities.

* Each pivot $f$ can receive a total of one at this node.
* Each vertex outside $S$ has capacity $`n/Q_i`$. An allocation $`z_{fj}`$ consumes this much of the pivot's capacity and the same amount at **each** vertex of $`V_j\setminus S`$.

Give each pair as much as its remaining amount and capacities permit. No capacity is returned. Discard all residual pairs for any pivot that filled its unit. Put all saturated outside vertices into the anchor set. Branch over every assignment on the newly internal edges, extending the old one. Pass the unallocated remainder of each surviving pair to every child. Empty branches may be continued with zero allocations.

Every positive residual pair has an outside endpoint newly anchored. Indeed, if the pivot has room at the end and a positive remainder survived, a vertex constraint must have bound at the time of its allocation. Thus each surviving pair loses at least one outside endpoint per level. There are at most $d$ possible endpoints originally. No pair with a pivot avoiding the final anchors needs a further round after $d$ levels.

The total allocation per node is at most $n$. There are at most $`dQ_i`$ newly saturated vertices. At depth $`i\ge1`$ the anchor set has size at most $`d^2Q_{i-1}`$. The logarithm of the number of nodes at that depth per tree is $`O_r(Q_{i-1}^2)`$, by multiplying the bounds on the number of possible internal assignments down a path. The sets can depend on earlier assignments. The bound counts branches, without treating the sets as predetermined across paths.

## A deterministic charge for a large decrease

Follow the branch given by the internal values in $x$. Fix a pivot $f$ of decrease at least $`\tau`$ that avoids all final anchors. Every contributing occurrence that was lost at $`x\setminus\{f\}`$ remains sensitive to $f$ after any internal restriction on this path, as the two words still witness the difference. Such pairs can only lose their amount by allocation or by saturation of the pivot. If the pivot did not saturate at any level, exhaustion of its contributing pairs charges at least $`D_f(x)/\tau\ge1`$ altogether. If it saturated, that level alone charged one.

Consequently some node on this path assigns the pivot at least $`1/d`$. Call pivots receiving at least that much at a node heavy there. The final anchors meet at most $`d^2 Q_d v=o(p)`$ edges. If $`T_\ell\ge\tau`$, at least $`\ell/2`$ of the first $`\ell`$ edges avoid them for large $n$. One node on the path therefore has at least $`\ell/(2d)`$ heavy pivots. Continuing the allocation on residual pairs after **every** round is important. A large total allocation alone could be spread so thinly that no single edge would give a useful gain.

## Many gains simultaneously

At a node with $`k\ge p/(2d)`$ heavy pivots, use just the allocations for these pivots. Write $M$ for their sum, so $`k/d\le M\le k`$. For each such pair with positive allocation choose a sensitivity witness for $f$ after imposing the internal assignment. Require every vertex of $`V_j\setminus S`$ to be outside $C$, the pivot mark to be optional, and all other noninternal edges in $`A_j`$ to have the permanent zero or one marks of the witness. Independently of the hypothetical internal assignment the unconditioned probability is at least

```math
q=2^{-d}3^{-r}.
```

These requirements do not inspect membership of vertices in $S$ or any internal edge mark. Their success is defined before checking whether the internal assignment can occur.

Let $Z$ be the allocation on successful pairs of these heavy pivots. Then $`\mathbb E Z\ge qM`$. For each independent vertex choice or mark the allocation of pairs inspecting it bounds its effect on $Z$. The sum of these bounds is at most $`(d+r)M`$. Each is at most $`n/Q_i`$, since each inspected edge has at least one endpoint outside $S$. The bounded differences inequality therefore gives

```math
\Pr[Z\lt qM/2]
\le \exp\left(-\frac{q^2 M Q_i}{2(d+r)n}\right)
\le \exp(-c_r Q_i/b) \qquad (3)
```

for a constant $`c_r\gt0`$, since $`p\ge n/(64b)`$. The root exponent dominates $`\log n`$. At later levels $`Q_i/(bQ_{i-1}^2)=Q_{i-1}/b\ge(\log_2 n)^2`$. Thus the failure probability after summing over every node, score and scale is smaller than any inverse polynomial for large $n$. It survives the count conditions and we can fix the graph also meeting property 1. No independence of the arms of the tree, or of different scores, was used.

For each such node let $G$ consist of the heavy pivots with successful allocation at least $`a=q/(4d)`$ individually. Since $`Z\ge qk/(2d)`$ and each pivot has capacity one, $`|G|\ge ak`$. They are all in $P$. Save the record with this node's anchors. From the node bound, the logarithm of the total number of records plus one is at most $`O_r(Q_d^2)+O(\log n)=o(n/b^2)`$. In particular the record family is only an analysis device. It is never expanded into the circuit.

## Actual gains without double counting

Choose the node of the deterministic charge for $x$ at the scale of $`T_\ell`$. It supplies a record with $`|G|\ge a\ell/(2d)`$. For $`f\in G\setminus U`$ and a successful pair at that pivot, its feature is zero at $x$. Its internal assignment agrees, its other remaining bits are the prescribed permanent marks and the pivot is still off. The deleted core edge cannot be in this feature. Its endpoints avoid $S$, whereas all vertices of this feature outside $S$ are outside the core. Inserting $f$ turns the feature on, even with further additions by monotonicity. This is precisely the [pivot implication](Pivot.lean).

Two **different** pivots cannot succeed for the same occurrence at this node. Both would be noninternal and each success would require the other pivot to have a permanent mark. In addition $`z_{fj}\le w_j/\tau`$. Thus all the gains charged to the fresh inserted pivots are distinct and available at their charged weights. Other occurrences can only increase from their state after deletion. This proves (2) with

```math
\delta=a/(2d),\qquad \gamma=a/2,
```

since $`\tau\gt T_\ell/2`$. Only one node and scale of a given score is used for a given deletion. The accounts at different nodes never have to be added to justify a gain.

## Verification

The concentration input in (3) and in the [light-edge argument](plant.md) is McDiarmid's bounded differences inequality, for example [Warnke, Theorem 1](https://arxiv.org/pdf/1212.5796#page=2) applied to the negative of the sum. The coordinates in (3) are the independent vertex choices and marks **before** count conditioning. The load bounds give the required deterministic changes, including when one mark appears in many terms.

[Charge.lean](Charge.lean) proves exhaustion under a strict decrease of remaining endpoints, the heavy-node conclusion at a given pivot assuming persistence of its lost pairs until paid or saturated, and the summation of gains for an exclusive allocation. In the last lemma take the charged amount per position to be the allocation times its scale on successful inserted pivots, zero elsewhere, and compare with increases relative to the graph after the deletion. The [pivot check](Pivot.lean) proves the corresponding local Boolean steps. Constructing the tree, confirming its hypotheses, the number of records and all probability estimates are hand arguments.

[packing.py](packing.py) stress-tests the allocation on 384 paths with arbitrary overlap, including all triangles on 22 vertices, and with weights from one through $`2^{50}`$. Multiplying the amounts by the scale permits integer arithmetic. It exercises 21,869 partial allocations, checks 10,543 high-loss charges on pivots avoiding the final anchors and tests 452 nonzero gain payments. It uses small vertex capacities to exercise the saturation steps and follows realized restrictions. This finite control makes no assertion that the asymptotic concentration bounds apply at 22 vertices.
