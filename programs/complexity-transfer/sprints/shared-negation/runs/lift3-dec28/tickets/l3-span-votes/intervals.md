# Rank, interval position and the best possible vote

**Decision for the comparison obligation.** Use the [fixed host, full closures and trial definition](parity.md) at every sufficiently large order. Retain the frozen split wiring and singleton charge. Let $`I=[l,b]\subseteq[0,P]`$ be a nonempty integer interval, $P=16v$. Write $`\rho_*(I,r)`$ for the largest worst-mask advantage over half of one mask-independent random draw with fresh binary labels, constants and target, one vector per port and rank at most $r$. Only the finitely many Boolean behaviors matter. These tests output target membership, so they are monotone.

Positive masks begin at weight $v$. Negative masks end at $P-16$. A column with an empty row misses at least sixteen ports. Without an empty row an odd right side requires an active edge, so at least two rows miss eight each. The empty-row cut with all other rows full attains the endpoint. Both classes occur at every weight between the endpoints by taking closures. Intervals seeing just one class need only its constant answer.

For intervals meeting **both** classes put

```math
 u=\min\{b-v,P-l\}.
```

This measures how far the entire interval reaches from its nearer end. For the constant $c$ of [the parity bound](parity.md#bound-at-a-single-weight) and integers $`1\le r\le cv`$,

```math
 \boxed{\displaystyle
 \log_2(1/\rho_*(I,r))=\Theta_h\big(1+u+\log_2(v/r)\big).}
 \qquad (1)
```

Here $h$ is the fixed edge expansion lower bound. Equivalently for fixed $u$ the advantage has order $r/v$, and for growing $u$ the constants in its exponential rate are left open. Consequently a sequence of intervals admits inverse-polynomial pointwise advantage at sublinear rank precisely when $`u=O(\log P)`$ on the orders seeing both classes. In that case rank one already suffices. Position alone can rule out sublinear rank, even at width one deep inside the promise. The deep-layer obstruction also applies if a trial evaluates several target tests with a sublinear **sum** of ranks and takes their AND. For that case use the direct sum with bundles and the span readout allowed in the parity bound.

## The two upper estimates on advantage

**Moving within the interval.** The largest value of $`\min(w-v,P-w)`$ over $`w\in I\cap[v,P]`$ is $`\min(u,\lfloor 15v/2\rfloor)`$. If the interval stays to one side of the middle use its nearer-to-middle endpoint, otherwise use a middle weight. Since $`u\le15v`$ this gives $`k(w)\ge\lfloor u/16\rfloor`$ in [the parity experiment](parity.md#bound-at-a-single-weight). Thus $`\rho_*\le C\exp(-\eta\lfloor u/16\rfloor)`$ for $`r\le cv`$. The binomial bound there can be stronger, for instance at $w=8v$.

**Paired masks at the ends.** Pick any $`w\in I\cap[v,P-16]`$. For every $r$ the following additional inequalities hold.

```math
 \rho_*\le
 \begin{cases}
 r/(2v) & v\le w\le P-30,\\[0pt]
 r/(v-2) & P-30\lt w\le P-16 .
 \end{cases} \qquad (2)
```

For a positive and negative pair the same draw accepts the former and rejects the latter with probability at least $`2\rho_*`$ under an optimal law. Fix the draw and average over these families of pairs.

1. Start with one fixed coherent assignment. For each vertex $i$ designate an incident edge to $j$. For the negative, flip just that address at $i$. Pad both masks identically up to weight $w$ outside $i,j$, possible since $`v+15(v-2)=P-30`$. The negative lies in the cut with just the chosen edge active and opposite demands at its endpoints, zero elsewhere. Choose one basis of the original **unpadded** enabled span modulo constants. If $i$ contributes no basis vector, all positive vectors still lie in the negative span, whatever the padding. Thus the trial separates at most $r$ of the $v$ pairs.
2. Take one base mask of weight $w+16$, containing a fixed coherent assignment and full except possibly at one vertex. For every edge with both endpoints full, trim each of the two rows to the eight tuples agreeing with the fixed address on this edge. That is the positive. Change one of these two halves to its opposite to get the negative. The same one-edge cut works. Both are submasks of the base. If neither row supplies a vector to a fixed basis of the base modulo constants, the negative already spans the whole base. At most $4r$ of at least $2v-4$ edges can be separated.

The pairs are chosen without the labels. Averaging the counts over the draw proves (2). In particular for $`v\ge4`$, $`\rho_*\le 2r/v`$. Since the advantage is also at most half, taking the maximum of the resulting lower bounds on its negative logarithm proves the lower side of (1), absorbing additive constants. This uses monotonicity under span inclusion. The parity experiment allowed arbitrary readouts.

## A positive clause for each local cut

For any odd cut (2) of [the graph experiment](parity.md#the-coupled-test-and-its-limit), OR together all ports violating the local equation. This is rank one, with label one on precisely those ports and target one. Every positive satisfies every such clause, since otherwise the edge addresses in its coherent assignment would sum twice to an odd total. It suffices to list cuts covering all relevant negatives. Let $L$ count clauses with repeats allowed, $m$ bound the number of rows touched per clause and $A$ bound the number of listed clauses touching any specified row.

### Low weights

Suppose the interval lies at weights at most $v+u$. Include each of the $v$ nonempty-row clauses from zero slopes with a single odd row. Include both opposing demands for each single edge, zero elsewhere, for $4v$ further clauses.

Take a negative passing all these clauses with witnessing slopes and demands $s,b'$ as in the parity experiment. Every row is nonempty. At most $u$ vertices have multiple tuples and all edges between singleton rows carry consistent addresses. For each connected component $T$ induced by the multiple rows keep just the slopes on edges incident with $T$. On $T$ retain the original demands. On each outside neighbor use the demand forced by its singleton tuple under the retained slopes. Elsewhere use zero. The mask satisfies all equations of this restricted system.

Summing the totals of the restricted demands over components gives the original odd total. Indeed the demands at singleton vertices were determined by their tuples. Terms from edges to multiple vertices occur exactly once on the two sides of this calculation. A singleton-to-singleton edge contributes twice with the same address to the original sum and disappears. This also rules out having no components at all. Some restricted system therefore has odd total.

List all connected sets $T$ of size $`1\le t\le\min(u,v)`$, all slopes on incident edges and all odd demands on the closed neighborhood, zero elsewhere. This covers the negative. This use of small groups is related to [Lift2's test of simultaneous choices](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/alice.md#quantitative-extension). Here each test is a single OR valid on the **entire** positive closure and the argument uses a negative witness.

A connected set has at least $t-1$ internal edges. Thus there are at most $3t+1$ incident edges including internal ones and at most $3t+2$ vertices in its closed neighborhood. There are at most $`16^{t-1}`$ connected sets of size $t$ containing a given root, by walking a spanning tree twice from it. For each root the list at this size costs at most

```math
 16^{t-1}2^{3t+1}2^{3t+1}=2^{10t-2}.
```

For total count allow $v$ roots. For incidence at a specified vertex allow five roots, itself or a neighbor. Including the initial clauses (at most nine incident per vertex), geometric summation gives valid bounds

```math
 L\le 6v\,2^{10u},\qquad m=3u+2,\qquad A=11\,2^{10u} . \qquad (3)
```

### High weights

Suppose the interval lies at weights at least $P-u$. Include the nonempty-row clauses. For a negative passing those, at each vertex incident to a nonzero slope at least eight ports are missing. Thus at most $`d=\lfloor u/8\rfloor`$ such vertices exist. The other vertices have zero demand. Some connected component of the active edges carries an odd total. Retain just its slopes and demands. The mask still satisfies the equations, now trivial outside this component.

List all connected sets of sizes $`1\le t\le\min(d,v)`$, all slopes on their internal edges and all odd demands on the sets, zero elsewhere. There are at most $2t$ internal edges. The cost per root per size is at most $`16^{t-1}2^{2t}2^{t-1}=2^{7t-5}`$. Here touching the specified vertex requires containing it. Including nonempty-row clauses we may take

```math
 L\le 2v\,2^{7d},\qquad m=\max(1,d),\qquad A=2\,2^{7d}. \qquad (4)
```

## Disjoint groups at rank equal to their size

Use whichever construction gives the chosen $u$. Greedily color the clauses so that clauses sharing a row have distinct colors. Each clause has at most $mA-1$ neighbors, so $mA$ colors suffice. Within each color form groups of at most $r$ clauses, filling each group before starting another. The number $B$ of nonempty groups satisfies

```math
 B\le L/r + mA .
```

One group of $g$ clauses is one trial. Use the $g$ unit vectors indexed by clauses, labeling each port by its clause's unit vector or zero if unused. No port needs two labels. Use the all-ones target. Membership is precisely the AND of those clauses. Draw each group with probability $`1/(2B-1)`$ and choose constant false (rank one with all labels zero) with probability $`(B-1)/(2B-1)`$. Positives pass every group and each required negative fails at least one. Both correct probabilities are at least $`B/(2B-1)`$. Consequently

```math
 \rho_*(I,r)\ge\frac1{4B-2}\ge \frac1{4(L/r+mA)} . \qquad (5)
```

For $r=1$ simply take $B=L$. For $`1\le r\le v`$ the right side of (5) is at least $`(r/v)\exp(-O(u+1))`$ by (3) or (4), proving the other side of (1). In particular the dependence on $r$ at bounded $u$ is matched to a constant factor, with the one-vector restriction enforced.

## Exactness and physical prices

Use nonuniform physical binary AND and OR and unary NOT, charging each producer once including any complemented input. Inputs, constants, wires, fan-out and depth are free. The cap is $`P^8`$.

**For (5) keep the list.** A group of $g$ clauses uses at most $16mg-1$ binary gates, since each clause reads at most $16m$ ports. The constant draw is free. For exact answers on the interval, simply AND all groups. This costs at most

```math
 16mL-1\quad\text{binary gates and zero NOTs}. \qquad (6)
```

In fact majority of the $B$ groups and $B-1$ false constants is exactly this AND. No coins or approximate answers remain. The list is polynomial for any $`u=O(\log P)`$ with degree depending on the implied constant. For example (6) is $`o(P^8)`$ on the low side for $`u\le(2/3)\log_2 P`$ and on the high side for $`u\le(15/2)\log_2 P`$, since the powers multiplying $`O(P(1+u))`$ are at most $`P^{20/3}`$ and $`P^{105/16}`$ respectively. These are sufficient widths.

**One exact circuit on the original domain.** The [reviewed split construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) already gives a full decision $F$ of size $`O(P^6)`$ with at most $`\lceil\log_2 P\rceil-16`$ NOTs. To explicitly use both tails at the widths above, round down to integers $`u_0,u_1`$ and let $`F_0,F_1`$ be their list decisions. Write $`H_j`$ for the input weight threshold at $j$. One implementation is

```math
 F_0\land F_1\land
 \big(F\lor\neg H_{v+u_0+1}\lor H_{P-u_1}\big).
```

All positives pass both lists. Negatives on a tail are caught by its own list and negatives between the tails by $F$. Charge (6) twice at the respective parameters, the full cost of $F$, at most $P(P+1)$ binary gates for all prefix thresholds, four final binary gates and one extra NOT. This is within the cap eventually. It illustrates coverage of all weights and gives no improvement on using $F$ alone.

**Arbitrary trials.** The rank limit is a description restriction. For instance any rank $`r\ge1`$ membership test can be built with at most $`P2^{r-1}-1`$ binary gates and no NOTs. For each form killing the constants and evaluating to one on the target require some enabled vector where it reads one. There are at most $`2^{r-1}`$ such forms, and a missing target admits such a separating form by extending a basis. Empty lists or empty clauses use constants. This exponential upper bound is no lower bound on shared implementations.

For a general trial with advantage $`\rho`$ use an odd number $T$ of independent draws with

```math
 T\ge (P+1)\ln(2)/(2\rho^2).
```

On any promised word with correct probability $`p\ge1/2+\rho`$, each wrong majority pattern has probability at most $`(p(1-p))^{T/2}`$. The sum is at most $`(2\sqrt{p(1-p)})^T\le\exp(-2\rho^2T)`$. A union over at most $`2^P`$ inputs fixes all answers at once, counting each word only at its own interval. Majority costs at most $T(T+1)$ binary gates by the prefix threshold recurrence, updating threshold $j$ by OR of its old value and the new bit AND the old threshold at $j-1$. Conversely any exact odd unweighted majority list of such tests yields bias at least $`1/(2T)`$ by drawing a uniform entry. Thus deep intervals under the rank limit require exponentially many entries in $u$, even if the list was designed deterministically. This counts entries with multiplicity. It does not bound gates after sharing or arbitrary real weights of vanishing margin.

For a partition of all weights into $N$ intervals, monotone trials costing at most $s$ gates each with a common advantage, $`q=\lceil\log_2 N\rceil`$ and $`Q=2^q`$, the [earlier selector and majority calculation](https://github.com/amcnamara/research-complexity/blob/0db962fa7345ec1a8e8b27016c9dbc098e153cca/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-span/comparison.md#a-sufficient-guarantee-and-the-price-of-an-exact-decision) gives

```math
 P(P+1)+N\big(Ts+T(T+1)\big)+6Q+q
 \quad\text{gates including at most } q\text{ NOTs}.
```

Compute weight thresholds once, pad to $Q$ leaves and propagate active flags down a balanced tree. At each depth OR the flagged midpoint tests, complement this answer once, then split all flags by the two polarities. This costs at most four binary gates per internal node. Selecting the flagged leaf costs at most $2Q-1$ more. If each trial uses $j$ NOTs already included in $s$, allow $NTj+q$ NOTs with separate copies. The interval containing weight $8v$ obstructs this route with inverse-polynomial bias at sublinear rank, irrespective of selector width.

**Boundary of the claim.** A small physical circuit need not give trials of small rank, and a representation of large rank can be cheap. No step extracts such a representation from an arbitrary separator. The [reviewed comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) with its induced packing, fixed-alphabet Index lifting and rational Tseitin degree premises remains unchanged. There is no complexity class consequence.
