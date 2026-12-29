# The price of one supported sign

**WINDOW · circuit · conditional candidate.** The [two-rank count](support.md#the-band-comparison) works by moving witnesses. There is a stronger obstruction if the actual producers implement the minimum on the full exterior domain with the selector flags held fixed. On one rank, the readout either needs many distinct observations or has to use a sign that already costs exponential monotone size. This applies even if every unused sign is deleted.

## Scope and bounds

Use the [exact model and coarsening](support.md#the-exact-premise), including both closures at zero error, the ordered split family fixed before the circuit, original singleton charge, $`P=16v`$ and total physical size $s$. Write $b$ for a bound on the number of vertices per group. Recall $`N=\Theta(P)`$, $`8\le d_i\le d`$ and $`D=\sum_i d_i`$. Use the three [Lift2 lower premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), induced packing, fixed-alphabet Index lifting and the connected rational Tseitin degree bound.

Freeze flags that are common to the live words of **one** rank

```math
R=D-N-j,\qquad 0\le j\le\lfloor N/2\rfloor .
```

After substitution the actual circuit is monotone. Allow any subset of [the supported entry signs](support.md#the-exact-premise), individual unary scores, liveness, single-edge compatibility, the final possible-parity flags for fixed edge subsets and guarded terminals. Each terminal uses active data and supported signs of its own exterior at its index, monotonically. It must accept every matched coherent input with these flags held fixed and be low on the tested positives below its index. The threshold guard is allowed. No other raw inputs reach the readout. One can make a fixed invertible binary **linear** change of active coordinates per array before row reduction, retaining the augmented contradiction convention and zero slots. Use a fixed column order per array. There is no invariance assumption on off-index coefficients.

Count distinct observations used at the final monotone readout, including terminal answers, as $m$. Each input socket can use one observation, so $`m\le 2s+1`$ after pruning. Bound each active mask by $L$ groups. A wire used with several interpretations need only have one legal interpretation at each socket. Use all the actual signs read inside a terminal, with no requirement to compute signs left out. Their cones may share gates arbitrarily.

There are absolute positive constants $`c_0,c_1,c_2`$ depending only on the supplied family and coarsening. For sufficiently large orders and $`1\le L\le c_0P`$, every such separator satisfies at least one of

```math
\begin{aligned}
 (L+1)\log_2(P(m+1)) &\ge c_1 P ,\\[0pt]
 \log_2(2s+1)&\ge c_2 P .
\end{aligned} \qquad (1)
```

In the second alternative below we find a **single used sign** with a cone of exponential size. Only the number of terminal masks and fixed parity tests is needed in place of $m$ in the first alternative. In particular, for $`L+1\le c_3 P/\log_2 P`$ with $`c_3`$ sufficiently small,

```math
\log_2(2s+1)\ge c_4 P/(L+1). \qquad (2)
```

Indeed substitute $`m\le 2s+1`$ in (1) and absorb $`\log_2 P+1`$ by taking $`c_3`$ small. This rules out every fixed polynomial at $`L\le P^{1-\epsilon}`$ for fixed $`\epsilon\gt0`$, including the literal $`P^8`$ cap, even for singleton intervals. If only polynomially many terminal masks and fixed parity tests occur at these mask sizes, the second alternative is necessary, however large the combining circuit. The constants can be very small.

## An induced subgraph after deletions

We use the following elementary fact twice. In a multigraph of order $n$, maximum degree $\Delta$ and edge expansion $a\gt0$, delete a set $S$ of at most $`\gamma n`$ vertices. For sufficiently small $`\gamma=\gamma(a,\Delta)\gt0`$ there is a remaining **induced** subgraph of order at least $`3n/4`$ and expansion at least $`a/2`$.

Repeatedly discard a nonempty set of at most half the current vertices with boundary in the current graph less than $`a/2`$ times its size. For the union $Z$ of the additional discards, the edges from $Z$ into what remains are at most $`a|Z|/2`$, by summing at removal. As long as $`|Z|\le n/2`$, expansion in the original graph gives $`|Z|\le 2\Delta |S|/a`$. There is no jump past half. Each next set $T$ itself has size at most $`n/2`$, so $`|T|\le(2\Delta/a)(|S|+|Z|)`$. Take $\gamma$ small enough that these bounds keep the total removed at most $`n/4`$ at every step. The process stops with the claimed expansion.

## Which single sign is expensive?

Write $`C=D_{\bar U}`$. For $`h\le D-N`$ we have $`C-h\ge N-dL`$. Shrink $`c_0`$ so this is at least $`N/2`$. The following supported signs then each need $`2^{\Omega(P)}`$ monotone gates.

1. The sign that there is no contradiction.
2. A right-side one in a coefficient pivot slot that can ever be one on a consistent matched projection.

Here and below an augmented last pivot clears the other right sides at inconsistency. A zero slot never supplies a one.

### All cut pins suffice

In physical coordinates the largest coefficient space $`W_*`$ is spanned by the internal active equalities $I$ and all unit rows on the active ends of the cut. It occurs under consistent pinning of every exterior cut end. Each consistent projection has coefficient space $`I\subseteq W\subseteq W_*`$. Both inclusions survive the fixed linear change. Every pivot of $W$ remains a pivot in $`W_*`$, since pivots are exactly the possible leading positions of nonzero vectors in the space.

Suppose the reduced row $f$ of $W$ at a pivot takes value one on a solution of this projection. If the corresponding reduced row $g$ of $`W_*`$ vanished on every internally legal assignment, it would belong to $I$ by double annihilation. It would then belong to $W$, with the same entries as $f$ on all pivots of $W$. These entries determine the row uniquely, a contradiction. Thus choose an internally legal vector with $g$ evaluating to one, and set the exterior cut pins from its physical cut coordinates. All solutions with these pins give this same right side. For the no-contradiction sign any such pins work.

### Leave a linear hard piece away from the cut

Use the [reviewed simultaneous construction](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) on the ordered split choice. Let $`n=\lfloor v/(10A)\rfloor`$ be its skeleton parameter. Take one packed induced expander of order $`t=\lfloor \xi n\rfloor`$ for a sufficiently small fixed $`\xi\gt0`$. This scale eventually exceeds $`\lceil\log_2 n\rceil`$.

Forbid the vertices of groups in $U$ and of all their quotient neighbors, at most $`b(d+1)L`$ physical vertices. To exclude a forbidden vertex of the piece, delete its skeleton cycle for a tuple, anchor, unit tree interior or within-cycle cell tree interior. For an intercycle cell tree interior delete one endpoint cycle. A cut link loses **all** its private interiors even in the split construction. This costs at most one skeleton vertex per forbidden vertex. After $`\xi`$ is fixed take $`c_0`$ small enough for the deletion lemma on the packed skeleton. Retain the induced expander on at least $`3t/4`$ skeleton vertices. Its Lift2 piece $J$ is disjoint from the forbidden vertices and has at most $At$ physical vertices by the tuple and tree counts.

For precision, the [simulation and equation (4)](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#simulate-each-source-under-every-adjusted-odd-charge) use only the retained induced expansion, with its constant now halved. Retain the full cycles, all their ambient tuples and unit trees, and cell trees just for retained edges. Both cycle coordinates survive. The induced piece is connected, the middle boundary on the source is linear in $t$ by the cycle rounding, and every adjusted odd charge works by the anchor path construction. Thus any rectangle DAG solving the internal two-address vertex search on $J$ over the full address and table product has $`\log_2`$ size $`\Omega(t)=\Omega(P)`$. We use this intermediate search result before any budget extraction.

### The two exterior inputs

On both inputs impose the chosen pins just at the **exterior ends** of the cut into $U$. The maps below depend separately on the row and the column. Active variables do not enter the sign.

* For a row on $J$, extend the addresses to all other edges by zeros except for the prescribed cut bits. At vertices of $J$ give just the resulting physical tuple. Elsewhere on the exterior give all tuples subject to the pins. This input has a live supporting subword at **exactly** $h$. At every exterior group meeting $J$ or touching the cut take only the extended assignment, costing at most $`d(At+dL)`$ dimensions altogether. First take $`\xi`$ small and then $`c_0`$ small so this is at most $`N/2`$. The remaining full exterior groups have capacity at least $h$. Free exactly $h$ boundary incidences there and keep all other bits as assigned, using all corresponding local tuples. Each such group realizes its coordinate subcube. The assignment satisfies every exterior equality. Because the cut is fully pinned, the projection has precisely the specified internal equalities and cut pins. This witnesses the sign.
* For a column choose constant tables on all edges not internal to $J$ making every vertex outside $J$ satisfy its equation. In each component outside $J$, root a tree at an edge into $J$, and solve from leaves to that edge with the other bits zero. Summing those equations leaves an odd adjusted charge on $J$. Use arbitrary internal tables there with this fixed adjustment. Keep all resulting exterior tuples subject to the same cut pins as before. Every vertex off $J$ allowed all tuples before pinning. **No live subword can have a consistent projection.** The only possible nonzero table slopes are on internal edges of $J$, all in the exterior. Sum the affine equations within each exterior group. Internal addresses cancel, and the resulting boundary equation holds also on its affine hull, including after any further permission deletions. Summing across exterior groups with common boundary addresses cancels every slope against the odd residual charge. This rules out both kinds of sign even if all active variables are free.

The table constants realizing a charge are independent of the pins on **addresses**. If sign specifications are imposed only on live exteriors, AND the sign with exterior liveness for $`O(P)`$ additional gates. Every row still passes. The only possible directed input differences are at vertices of $J$, where a full tuple present on the row and absent on the column certifies a defective vertex of the adjusted internal instance. For each reachable gate or input take the rectangle where its row value is one and its column value zero. The output rectangle is full. At OR the row chooses a high child, and at AND the column chooses a low child. The children cover and each nonempty input sink decodes by its vertex. There are at most $`2(s'+O(P))+1`$ nodes for a cone of $`s'`$ actual gates, by counting incoming wires. Hence $`\log_2(2s'+1)=\Omega(P)`$, with free sharing. This is the step using the sign's required values on **all** exterior inputs after freezing flags. The column can be far above the index.

## Why a costly sign must be used

Assume the first alternative of (1) fails. We build a positive $x$ and a negative $y$ of rank $R$. Single observations cannot drop from $x$ to $y$ unless they use a sign of the preceding kind. The two words will have the same individual group scores.

### Choosing many connected sets

The quotient multigraph has positive expansion $\delta$, since each physical shore has at least as many vertices as its number of groups. Forbid the following sets.

* Every terminal mask, and every singleton.
* For each fixed parity test, contract its selected edges to the group graph, retaining groups incident only with selected internal edges as loop vertices. Forbid the vertex set of every support component of size at most $`N/4`$.

Here contraction means identifying vertices in each group and retaining the selected edges. There are $`Q=O(N(m+1))`$ forbidden sets, each of size at most $`N/4`$ by decreasing $`c_0`$. We will take the least odd integer $`k\gt L`$ and find disjoint connected group sets $`W_1,\ldots,W_k`$, none contained in any forbidden set, with total size $`w\le\gamma N`$. Use a constant $\gamma$ small enough for the deletion lemma on the quotient, with $`\gamma\le1/8`$ and $`d\gamma\le1`$.

After deleting previously chosen sets, take the induced core from that lemma, with expansion $`\delta/2`$ and at least $`3N/4`$ vertices. Use the uniform stationary walk there with matrix $`M=I-\mathcal L/(2d)`$, for combinatorial Laplacian $`\mathcal L`$. This matrix is symmetric, stochastic and positive semidefinite by the edge energy bound $`2d`$. For $f$ supported on the intersection with one forbidden set $F$, summing level cuts of $`f^2`$ and using Cauchy gives

```math
\frac{\delta}{2}\sum_u f_u^2
\le\sum_{uv\in E}|f_u^2-f_v^2|
\le \left( 2d\sum_u f_u^2 \sum_{uv\in E}(f_u-f_v)^2\right)^{1/2}.
```

Every level set of positive height has at most half the core size. Consequently the principal submatrix on that intersection has norm at most $`1-\delta^2/(16d^2)`$. The probability of staying there for $q$ steps is at most this bound to the power $q$, by applying the submatrix power between all-ones vectors and dividing by the core order. For $`q=O(\log_2(Q+2))`$ the union bound is less than one. Take the visited set of one successful walk. It is connected and has at least two vertices.

Repeat this choice. The cumulative size is at most

```math
(L+2)(q+1)=O\big((L+1)\log_2(P(m+1))\big)\le\gamma N
```

by the failed first alternative with sufficiently small $`c_1`$. This proves existence with no randomness in the circuit. The proof uses only the number of terminal masks and fixed tests to bound $Q$.

### One rank with many independent odd components

Use slope one on all physical internal edges of the groups in each $`W_i`$ and on a spanning tree joining those groups inside $`W_i`$. All remaining slopes are zero. On each resulting connected physical component prescribe parity one at one endpoint of a tree edge, zero at every other vertex. Prescribe zero outside as well. These demands sum to one since $k$ is odd. They arise from the original public charge by choosing the common table offsets. The difference from the public charge has even sum and is an incidence boundary on the connected host.

Take the corresponding column, and further pin to zero one end of each of $`N+j-w`$ distinct crossing edges between groups outside all components. There are at least $`4N-dw\ge3N`$ such edges. This is $y$. For $x$ keep slopes and pins but use zero demands throughout, so the all-zero assignment is coherent.

In either word a group on a tree has its single parity equation on tree incidences. Summing gives necessity, and solving an internal spanning tree gives sufficiency. Even a leaf group has a tree incidence. Its dimension is $`d_i-1`$. All other groups allow every boundary choice subject just to their pins. Both words are live with rank $`D-w-(N+j-w)=R`$.

Every edge passes compatibility on $y$. An unused edge allows zero, and a used edge lies in a connected used component on more than two vertices, so one endpoint permits either value. If a tested parity is constant on local choices on $y$, each unused edge has coefficient zero by its unpinned end. At every vertex of a used component, a constant local linear form on unpinned variables has coefficient zero or the defining slope vector. Adjacency forces the same choice throughout that component. Thus a nonzero constant test would be a union of entire used components. After contracting groups it would have some $`W_i`$ as a support component, excluded by construction. Every listed nonzero test has both flags on $y$. Zero gives even on both words.

### Transfer through the readout

Every allowed mask misses at least one whole component, since $`k\gt L`$. For $y$ and **every live exterior subword** the projected system is inconsistent. Sum the equations on a missed component, which has odd demand and no used exits. This relation persists on hulls. Hence at any witnessed rank the contradiction bit is one and every other right side is zero.

For a high direct sign on $x$, $`h\le E(x)=E(y)\le R`$. Move its witness to $y$ by toggling a tree incidence at each exterior demand vertex that changes. These are group boundary bits, toggled at the indicated ends only. The permutation carries local physical subwords to physical subwords and preserves ranks and directions. By [coefficient transport](support.md#moving-a-witness), also after a fixed linear coordinate change, each high coefficient sign transfers. A high contradiction sign or a zero right side in a coefficient row transfers by inconsistency. The only possible losses are exactly the two costly kinds, since a witnessed one in a coefficient row requires a consistent system.

A terminal with $`h\gt E(y)`$ is low on $x$ by the guard. For every other terminal each $`W_i`$ has a group outside its mask by construction. In one such group per component flip the demand at an endpoint of a tree edge in that group. This makes every component even, changes no active data of $y$, and leaves all dimensions unchanged. Solve on the connected components to obtain a coherent assignment with unused addresses zero. Restrict exterior free coordinates to this assignment until the rank is precisely $h$. In each tree group all but one tree incidence and every unused incidence may be fixed independently. Elsewhere fix the free incidences. This realizes **every** intervening rank and supplies a matched coherent input. The terminal must accept it.

Translate that matched exterior subword back into $y$ by toggling the indicated incidences. The same argument transfers all its high signs except possibly the two costly kinds. If no such high sign is used, monotonicity with the same active data forces the terminal high on $y$. A threshold guard passes there. Each terminal may use a different coherent adjustment. All comparisons are against the **same** $y$.

The readout must fall on this pair by the two closures. Thus some actual sign of the costly kind is used at $`h\le D-N`$. Its cone proves the second alternative of (1). This argument charges neither a set of unused array entries nor a copy of a shared producer per terminal.

## Gates, alternatives and failure points

* With the full-domain signs, the price in the second alternative applies to one actual positive cone before **and** after sharing. Even many selector values do not help. With only the first alternative and $`L+1\le c_3P/\log_2 P`$, there are already $`2^{\Omega(P/(L+1))}`$ required observations at a single flag value. No sum of lower bounds over flags enters either estimate.
* If a terminal itself must compute the least extension of matched feasibility, set all active lists full. It then computes the supported no-contradiction test, since the interior imposes only the fixed active equalities. Even direct implementation faces the same cone bound at the indicated indices. For ordinary terminals the acceptance and guard conditions in [the first proof](support.md#terminal-access-and-the-first-escape) matter. An unguarded active channel at a full exterior index escapes the comparison, with totals $`O(P^7)`$ separately and $`O(P^6)`$ shared including the selector at gap six, and the reviewed saving of seventeen.
* The distinction between actual and hypothetical inputs is essential. The single-sign argument uses rows and columns above the selected rank. If the minimum is imposed only while the **total** rank really selects these flags, this proof first fails at the column rejection. The [two-rank comparison](support.md#the-band-comparison) needs the specified values on the tested inputs and the stated matched acceptance of the terminal. A different code that erases coefficients upon contradiction would also require a new transport argument. The result does not price arbitrary fusions eliminating the observations, nor does it improve the unrestricted NOT bound.

The [checks and source notes](checks.md) distinguish the deductions, finite tests and formal coverage. The next question is whether enforcing support just on the selected total ranks permits a polynomial implementation of the single-rank observations. A proof using high exterior columns would need to justify their signs under that weaker hypothesis.
