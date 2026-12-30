# Dense orders and completion counts

**DEGREE · author audit for transfer.** All historical paths below are pinned to `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. I read the earlier proofs before testing them. This is outside the independent CHECK procedure.

In the [mixed experiment](../../../../../cancellation-boundary/EXPERIMENT.md) let $m$ be a positive multiple of four, $q=9m/2$, $e=\binom q2$. Each of $q$ rows is paired once or exits to one of $m$ repeatable labels. Each label has a free bit $`x_i`$ and three private rows, the ports. The own exit indicators are $`y_{ia}`$, zero if paired. The old hull $`K_0`$ displays bits, pairs, exits and $`z_{ia}=x_i y_{ia}`$ for $a=1,2$. Append $`U=\sum_i x_i y_{i3}`$ to get $K$. These are convex hulls of complete records. Write $f$ for nonempty faces including the whole hull, with logs base two.

## First failure test

In the [historical cubic check](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-boundary/review.md) both directions actually work with **one** price on $U$. In the pinned penalty the third products all have coefficient $+1$. The other direction uses $-2$ on all of them. Take the four labels of the complete graph, use one row per incidence and a center per edge. Write $y$ for an incidence's own exit and $z$ here only for its edge to that center.

* Require centers to match incident ports, ports to use that edge or their own exit, and $`x_i(1-y)=0`$ at each incidence. These are simultaneous zeros of nonnegative penalties. Selected endpoints must be stable. For an edge with neither end selected choose the matching end freely. There are $`2^r`$ choices with $`r=6-3|S|`$ for stable set $S$.
* Maximize the sum of $`x_i+2y-2x_i y+z`$ over incidences. Each term is at most two. Equality requires the own exit for an unselected label and the center edge for a selected one. Again precisely the stable sets extend. Now the $r$ idle centers can pair or take any exit. With $j$ pairs, choose their $2j$ rows, their pairing and the remaining labels. This gives

```math
T_r=\sum_{j=0}^{\lfloor r/2\rfloor}
\frac{r!}{(r-2j)!\,2^j j!}4^{r-2j}.
```

The empty set and four singletons give $64+4\cdot8=96$ versus $8671+4\cdot76=8975$. After taking each face and projecting to the bits the scalar response in **every** secondary direction $c$ is the same $`\max(0,c_1,c_2,c_3,c_4)`$. Ties lift with very different multiplicities. A fortiori the number of physical covers per complete record cannot be charged by this observation alone. The [marked-cover closeout](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md) concerns other readings as well. No uniqueness premise transfers from it.

## The full old array

The [earlier bound](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-faces/matching.md) gives $`\log f(K_0)=e+qm+\Theta(m\log m)`$, equivalently $`d_0+\Theta(m\log m)`$ for $`d_0=e+qm-q+3m`$. Here is an alternative check of the leading upper coefficient. It avoids the signed multigraph image identity by charging whole tie menus.

Fix a price. For a row not at a first or second port, record its best exits. For each of the first two ports record its best ordinary exits (all except its own) and, for each owner bit value, which of own and best ordinary attain the maximum. At each label record all optimal bit choices for each of four availabilities of its two rows. This takes at most $qm+O(m)$ bits. Given an original partial matching, availability means unmatched. Each local table adds the bit price once and the best exit score at each available port including its product price. These independent optimizations recover **all** best completions since labels have no capacity. It remains to specify the set of optimal original partial matchings.

For table entries $A,B,C,D$ in order $00,10,01,11$ set $k=A+D-B-C$, $P=\max(k,0)$, $Q=\max(-k,0)$. Grant credits $B-A-Q,C-A-Q$ for the two available ports. Add a parallel bonus edge worth $P$ and a private vertex joined to either port by edges worth $Q$. The available bonus is respectively $0,Q,Q,\max(P,Q)$. Adding $A$ and the credits gives the table in all four cases since $\max(P,Q)-2Q=k$. Other rows get their best exit credit. Give all credits initially and subtract the two endpoint credits from each **original** edge price. This is the [reviewed availability reduction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-boundary/review.md). Restriction of the optimal auxiliary matching set gives exactly the optimal original matching set. Keeping parallel labels distinct matters even at a tie.

To complete partial matchings on $v=q+m$ vertices, give each vertex its own outlet in a private triangle with two fresh vertices. Chain consecutive triangles by an edge from the second fresh vertex to the first fresh vertex of the next. Match every unused vertex to its outlet. If $v$ is odd append one extra triangle without an external attachment. In either case the number of remaining triangle vertices is even, since the number of used outlets has the parity of $v$. The outgoing link at each triangle is forced by the parity left after the incoming link and outlet are settled. Remaining vertices internally number zero or two. The final parity guarantees completion. New edges cost zero. This adapts the [historical parity chain](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/control.md). The resulting graph has $e+O(m)$ edges and $O(m)$ vertices.

For a loopless multigraph with $s$ edges on $v'$ vertices, each nonempty perfect matching face is determined by a slack mask and a laminar family of tight odd cuts. Here are the checks on that step.

1. Use [Edmonds, Theorem P](https://doi.org/10.6028/jres.069b.013) on the degree-one face. For parallel edges first sum them, then split each chosen edge in proportion to its labeled fractions. For minimization, dual tightness requires zero on positive-slack edges and exactly one crossing on every odd cut with positive multiplier. These conditions suffice as well.
2. Orient cuts away from one root, admitting singleton cuts. Minimize the secondary sum of multipliers weighted by $`|A|(v'-|A|)`$ among optimal duals. It is a feasible LP bounded below. For crossing positive sets $A,B$, transfer their smaller weight to the intersection and union if the intersection is odd, or to the two differences otherwise. Old cut sum minus new cut sum is twice the edge indicator between the differences in the first case, between the intersection and the exterior in the second. Transfer this residual to edge slacks. The primary optimum is unchanged. The secondary decrease is strict by evaluating the same identity in the **complete** graph, even if the actual residual vanishes. The omitted root ensures nonempty exterior. This verifies uncrossing. Compare [Svensson and Tarnawski, v2, Lemma 2.2](https://arxiv.org/pdf/1704.01929v2#page=11) on spanning all tight cuts.
3. Adjoin singletons and the full set. The inclusion tree has at most $2v'-1$ nodes since internal nodes have at least two children. Parentheses in any child order, membership flags and a permutation of the leaves suffice. Thus the log count is at most $s+\log(v'!)+O(v')$. Adding the menu cost gives $e+qm+O(m\log m)$. No count of individual completions enters.

For the matching lower check take a root and spare and order the other rows in unordered pairs. Require each prefix consisting of root and $i$ pairs to have $i$ internal matches. Retain each pair internally, every edge to root or spare and one bridge between consecutive pairs. Allow arbitrary masks elsewhere, keeping one exit per row plus arbitrary extra exits. The all-internal matching with root paired to spare witnesses feasibility. Any chosen member of a pair can be left free at its step by matching its mate to root, and carried forward to any later step by internal pairings. This realizes each permitted later edge and each spare edge. Replacing the spare edge by two exits realizes every permitted exit. To read the order restrict the recorded winners to perfect matchings. Among odd sets of size at least three omitting the spare, tightness in the all-internal witness requires either root and whole pairs, or one split pair and no root. In the latter case send a whole pair to root and spare to break tightness. In the former any nonprefix has an outside pair immediately before an inside pair. Use their bridge, the outside mate to root and inside mate to spare. This keeps all prefix equalities and breaks that set's tightness. Thus masks and order are recoverable. There are $`(q-2)!/2^{(q-2)/2}`$ orders and $e+qm-O(q)$ free permission bits.

## What the diagonal argument needs

In the [historical dense construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-faces/diagonals.md), $p$ is a power of two at least two, $1100p\le m$. The $`p^2`$ bipartite array entries are **actual** row pairs. Write $M$ for their indicator matrix. The dyadic registers there use occupation counts and relative first moments. Shifting the right block by its half-length adds half-length times its count to the summed moments. Thus at the roots we have $`t=|M|`$ and $`S=\sum_{(a,b)\in M}(a+b)`$ for zero-based indices. With $c+w=(2p-1)t$ and unsigned selector and slack of widths $\log p+1$ and $2\log p+1$, the empty choice fixes both to zero. On nonempty matchings every actual diagonal selector fits. Expanding

```math
\sum_{(a,b)\in M}(a+b)^2-2cS+tc^2
=\sum_{(a,b)\in M}(a+b-c)^2
```

gives exactly the single-diagonal test after the arithmetic equations, including digit products, are enforced. The selector need not be guessed separately in each objective. Every subset on one anti-diagonal is a matching and has its required completion.

The order-dependent part subtracts the chosen edge ranks from $t(t+1)/2$. Within one diagonal of length $j$ the $t$ sorted chosen ranks dominate $1,\ldots,t$ term by term. Equality holds precisely for the prefix. Consequently **all** prefixes across **all** diagonals win in the same direction. After forgetting every completion, the tied array points still determine the tuple by taking successive differences on each diagonal. The empty array occurs once in this projected set and the nonempty prefixes number $`p^2`$. These differences form the array unit basis. The number of tied sets is

```math
B_p=p!\prod_{j=1}^{p-1}(j!)^2,\qquad
\log B_p=p^2\log p-O(p^2).
```

Indeed the lengths sum to $`p^2`$ and $j\log(p/j)=O(p)$ per diagonal. This recovery uses the projection **of a priced face**. Project first to just the array and any price tying all these prefixes to the empty array must vanish by differencing. Keeping a height observation is essential.

The assignment of copy ports works also at a two-copy path, with its sole link between the two third ports. Longer paths link third to next second until the last two thirds are linked. All third ports are used once, so the disagreement sum really has just $-2U$ as its third-product term. Budget and price checks for a modification are supplied separately. The [earlier closeout](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) correctly distinguishes log face count from optimal lift cost. The old laminar estimate alone supplies no small lift.

## Attribution and checks

[Castillo and Ferroni, August v1, Theorem 3.1 and proof](https://arxiv.org/pdf/2608.27247v1#page=6) already use the triangular sum and the smallest coefficients to exhibit simplicial facets on a constructed binary hull. The [prefix report](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) and the dense ticket are internal precedents for simultaneous orders. The latter already gives the absolute positive lift and scalar lower bounds on the full display. No new credit for those counts or independent verdict is intended.

From the repository root I ran these pinned checks on the original construction.

```sh
t=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets
python3 -B "$t/aggregate-faces/arrays.py"
python3 -B "$t/aggregate-faces/chains.py"
python3 -B "$t/check-boundary/check.py"
```

The runs reported $25$ and $1665$ matching-selector cases, $2$ and $3456$ distinct orders at sides two and four, and wiring budgets through side $512$. They checked all $1024$ permission masks on eight vertices, matching chains through twelve vertices, $19683$ local table cases each with ten original matching choices and both cubic totals above. These finite checks supplement the hand arguments. No new formal verification of these historical claims.
