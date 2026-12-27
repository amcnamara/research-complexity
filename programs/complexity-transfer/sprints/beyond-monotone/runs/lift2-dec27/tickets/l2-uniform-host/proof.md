# One four-regular host at all negation budgets

**HOST · circuit · conditional hand proof.** For every sufficiently large integer $v$ choose a simple four-regular graph $`G_v`$ on exactly $v$ vertices with edge expansion at least one absolute positive constant. Mark **one** vertex, of charge one, and give the others charge zero. These choices can be made so that simultaneously for every integer $`k\ge0`$,

```math
\log_2(2C_k(G_v)+1)\ \ge\ c\left(\log_2 v+\frac{v}{2^k}\right).
\qquad (1)
```

Here $`c\gt0`$ is independent of $`v,k`$. Use the [closed two-address promise](../../../../CONTROL.md#the-promise-matters). There are $`2v`$ edges with one address bit and two table bits apiece, hence private lengths $`2v,4v`$. At a vertex there are sixteen ports, one per incident address tuple, so $`P=16v`$. Accept every superset of an address indicator vector. Reject every subset of a table vector, which marks a tuple exactly when its four selected bits sum to the public charge modulo two. Count all physical binary AND and OR gates and unary NOT gates in a deterministic exact separator, minimizing under a cap of $k$ NOTs including input negations. Depth and reuse are unrestricted. Inputs, constants and wires are free. No error or coin is used.

The proof uses a graph packing and two statements in an external lifting release. It extends the [budget-dependent four-regular construction](https://github.com/amcnamara/research-complexity/blob/56fc7972baa12e614ca1c629bef1fa59db01b72d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/regular.md) and the [disjoint restriction argument](https://github.com/amcnamara/research-complexity/blob/dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md). The new step is to put a **single** tuple and tree construction on the ambient packing. Cutting to an induced set changes the list of source variables at a vertex. We keep every physical tuple, supply the missing coordinates locally and retain two incident cycle edges even at the cut. Different scales can reuse both edges and tuples.

## Graph and lifting premises

Use the graph assertion of [neg-host-induced](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md), including its [gap](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/gap.md) and [order](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/words.md) arguments, [independently reviewed as a graph statement](https://github.com/amcnamara/research-complexity/blob/c2a5bfcca1f325c07d34d3f9f41666a967d1a2d7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-packings/review.md). Fix constants $`\Delta,h,\rho`$ with $`h\gt0`$ and $`0\lt\rho\le1`$. For all sufficiently large $n$ there is a simple graph $`F_n`$ of maximum degree at most $`\Delta`$ on $n$ vertices. For **each** integer $`\lceil\log_2 n\rceil\le t\le n`$, it has disjoint sets of size $t$ covering at least $`\rho n`$ vertices, each inducing edge expansion at least $h$. Expansion here counts crossing edges per vertex on the smaller side. In particular the choice $`t=n`$ gives expansion of $`F_n`$ itself. No isomorphisms, algorithms for the sets or matching lower bounds are required. We use this earlier hand theorem as a premise.

For edge values $z$, charge $`\tau`$ and incidence matrix $`\partial`$, write $`\partial z+\tau`$ for the defect vector over $`\mathbb F_2`$. The search answer is **any vertex** of defect one. Index of alphabet $q$ has one address in $`[q]=\{0,\ldots,q-1\}`$ and an unrestricted table of $q$ bits per edge. Count physical rectangle DAG nodes including sinks, full product at the root, children covering parents, arbitrary overlap, enlargement and reuse.

Fix $`q=2^{32784}`$ once. From McGuire's [lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) with [this witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) over the rationals and the [connected degree theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83), any size $s$ Index DAG at this alphabet on a connected simple source of order at least four with odd charge satisfies

```math
b\le 3\cdot256\lceil\log_2(2s)\rceil,\qquad
\log_2 s\gt b/768-2,
\qquad (2)
```

where $b$ is the least boundary of a shore of size between one and two thirds of the order. See the [definitions](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37), [cut predicate](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) and [earlier source check](https://github.com/amcnamara/research-complexity/blob/a7cc520868373e0d428b4efe73a7ab5ebcced460/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host/proof.md#source-theorem-and-its-price). Both external statements are assumed at that pin. In particular there is no regularity requirement on this source.

## Split the degree once

First allow **any** simple skeleton $F$ of maximum degree $`\Delta`$ with $n$ vertices and $m$ edges. Replace each vertex by a cycle of $`L=\max(4,\Delta+1)`$ sockets, one reserved. Assign the incident edges injectively to the remaining sockets and add one link for each edge between its assigned sockets. Call the resulting graph $B$. A set $S$ of $t$ vertices of $F$ specifies the induced graph $`B_S`$ on all its cycles. It has $`Lt`$ vertices, $`Lt+|E(F[S])|`$ edges, and degrees two or three. Every socket retains both its cycle edges. It is connected whenever $`F[S]`$ is.

More generally the following rounding works for cycle lengths between four and $J$, also with added intra-cycle chords. If $`F[S]`$ has expansion $h$, take a cut of the replacement with smaller side $w$ and boundary $d$. There are $`p\le d/2`$ split cycles. Round each cycle to its representative's side, and let $a$ be the smaller rounded count in cycles. The side with fewer representatives originally contained at most $`J(a+p)`$ vertices, hence $`w\le J(a+p)`$. A link crossing after rounding either crossed before or touches a split cycle. Therefore $`ha\le d+\Delta p`$ and

```math
d\ \ge\ \frac{h w}{J(1+(\Delta+h)/2)}.
\qquad (3)
```

In particular the middle boundary of $`B_S`$ is at least $`\lambda t`$ with $`\lambda=h/[3(1+(\Delta+h)/2)]`$. The argument even permits isolated vertices of $`F[S]`$ when $`t=1`$.

## Build the two-address graph before seeing any set

Construct a simple subcubic graph $H$ from **all** of $B$. Fix orders for the incident edges and any deterministic tree shapes.

* At socket $u$ make one vertex per tuple in $`[q]^{\deg_B(u)}`$.
* For every edge $e$ of $B$ and every $`j\in[q]`$, make a tree with precisely the tuples at its two ends having entry $j$ at $e$ as leaves. Use fresh trivalent internal vertices.
* At each reserved socket make one more such tree, a unit tree. Its leaves are all the tuples there and one fresh anchor for this cycle.

Each cell tree has at least $`2q`$ leaves, and each unit tree has $`q^2+1`$. No tree contains a leaf-to-leaf edge. Interiors are private and tuple degrees are at most three, including the extra incidence at a reserved socket. There are no parallel edges. For the counts let $T$ be the number of tuples, $R$ the number of trees and $W$ the sum of their leaf counts. Then

```math
\begin{aligned}
T&=2m q^3+(Ln-2m)q^2,\\[0pt]
R&=q(Ln+m)+n,\\[0pt]
W&=6m q^3+2(Ln-2m)q^2+n(q^2+1),\\[0pt]
N=|V(H)|&=T+n+W-2R,\qquad M=|E(H)|=2W-3R.
\end{aligned}
```

Indeed a trivalent tree with $`\ell`$ leaves adds $`\ell-2`$ interiors and $`2\ell-3`$ edges. Since $`W\le3T+n`$, we have $`N\le An`$ for $`A=(4L+2)q^3`$. All repetitions of a table bit cost physical edges.

For $S$ keep all tuples and anchors of its cycles and the interiors of their unit trees and **only** the cell trees for edges of $`B_S`$. Write $`U_S`$ for this set. Its induced graph consists of exactly those trees, since every tree edge touches its private interior. Disjoint sets give disjoint $`U_S`$ even if an edge joins the sets in $F$. For connectivity, two tuples at a socket differing in one coordinate agree on at least one retained cycle edge, so are joined by its cell tree. Changing one coordinate at a time connects the whole tuple set, including tuples never used in the simulation. The retained trees join adjacent sockets and their anchors. Thus $`H[U_S]`$ is connected for connected $`F[S]`$. This property would need justification for degree splitting that leaves a single internal coordinate.

## Simulate each source under every adjusted odd charge

Fix a connected $`F[S]`$ and choose a reserved socket $`u_0`$ in $`B_S`$. Give the source the single charge at $`u_0`$. Let $o$ be the corresponding anchor. Alice has $`(Lt+|E(F[S])|)\log_2 q`$ source bits and Bob has $`(Lt+|E(F[S])|)q`$ independent source bits. There is no promise on their pairs. At each socket Alice selects the tuple given by her source addresses, padding an absent link coordinate by zero. For a cell tree $`(e,j)`$ enable the unique path between the two selected tuples if $`x_e=j`$, and no edge otherwise. In the unit tree at $`u_0`$ enable the path from $o$ to the selected tuple. Enable nothing in all other unit trees. Alice supplies this enable bit on each edge.

For **any** odd charge $`\sigma`$ on $`H[U_S]`$, fix a public edge mask $a$ with $`\partial a=\sigma+\mathbf 1_o`$. This exists by evenness and connectivity. Pair the ones and add connecting paths modulo two. Bob supplies $`(a_f,a_f+y_{e,j})`$ on edge $f$ of cell tree $`(e,j)`$, and $`(a_f,a_f+1)`$ on unit edges. The addresses depend only on the row and tables only on the column, with no dependence on the other private input.

After adding $`\sigma`$, the mask contributes just $`\mathbf 1_o`$. The active unit path cancels it and delivers the unit charge to the selected tuple at $`u_0`$. Enabled cell paths deliver the selected bits to the two selected endpoints. Path interiors cancel. Thus the defect vector is exactly the source defect at each selected tuple and zero elsewhere. A sink naming a tuple can always decode to its socket. Other sinks have empty pullback and can name any socket. Pull back every rectangle under the two separate maps. The root remains full, every cover survives and the same physical DAG works without splitting sinks.

Consequently if $`D(U_S)`$ denotes the minimum two-address vertex search size on this induced graph, also minimized over its odd charges, (2) and (3) give

```math
\log_2 D(U_S)\gt\lambda t/768-2.
\qquad (4)
```

The charge $`u_0`$ belongs only to the auxiliary source. Neither it nor $`\sigma`$ specifies a change to the public charge of the host.

## Complete to the prescribed order and fix the charge

Use $`F=F_n`$ for $`n=\lfloor v/(10A)\rfloor`$. Follow the [request construction](https://github.com/amcnamara/research-complexity/blob/56fc7972baa12e614ca1c629bef1fa59db01b72d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/regular.md#completion), with the following exact order adjustment. Completing $H$ would take $`r=4N-2M`$ core vertices, one for each request for a missing incident edge. Thus $r$ is even and $`N\le r\le4N`$. The provisional cost $`N+r\le5An\le v/2`$ leaves at least 32 vertices for all sufficiently large $v$. Before completing, add some isolated vertices and some independent edges disjoint from $H$. An isolated vertex costs five including requests and an isolated edge costs eight. Choose between zero and four edges to ensure the remaining difference is a nonnegative multiple of five, then fill it with isolated vertices. If the enlarged order is $`N'`$ and edge count is $`M'`$, then

```math
r'=4N'-2M',\qquad N'+r'=v,\qquad r'\ge N'.
```

Take a disjoint simple cubic expander of order $`r'`$ with uniform expansion $`\delta\gt0`$. For completeness it can also be built from the same graph premise. Fix an even integer $`J_0\ge\Delta+4`$ and take $`l=\lfloor r'/(J_0+1)\rfloor`$. Replace each vertex $i$ of $`F_l`$ by a cycle of length $`J_0+(\deg(i)\bmod 2)`$ initially. The unassigned order is even by the handshake lemma and lies between zero and $`l+J_0`$, hence at most $`2l`$ eventually. Add two places to each of enough distinct cycles to reach $`r'`$. Assign links at consecutive places. On each cycle the unused places form an even interval of length at least four. Match the first half in order to the second half. No such pair is adjacent on the cycle, even when all places were unused. This gives the required cubic graph by (3) with $`J=J_0+3`$ and the expansion of $`F_l`$.

Match requests bijectively to the core vertices. Every final vertex has degree four, distinct requests of a vertex have distinct endpoints, and the induced graphs on the $`U_S`$ are unchanged. The edge count is $`M'+r'+3r'/2=2v`$. On the side of any cut with at most half the core vertices, let $u$ be the total vertices and $a$ the core vertices. The core gives at least $`\delta a`$ crossing edges, and the other $`u-a`$ vertices request at least $`u-a`$ edges, at most $a$ ending inside. Thus the boundary is at least $`\max(\delta a,u-2a)\ge\delta u/(2+\delta)`$, sufficient even when this side is larger. Charge the first core vertex alone. This completes the host, all ports and the charge before choosing $k$. The construction also works with the earlier [all-even-order cubic core](https://github.com/amcnamara/research-complexity/blob/56fc7972baa12e614ca1c629bef1fa59db01b72d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/regular.md) when the skeleton itself lacks expansion.

## Extract from disjoint pieces without paying for copies of a gate

Here is the [disjoint restriction proof](https://github.com/amcnamara/research-complexity/blob/dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md) in the present notation. Take $`Q=2^k`$ disjoint connected induced pieces of the host, in any order, and a separator with $s$ gates including $`j\le k`$ NOTs. Then

```math
2s+1\ \ge\ \min_{1\le i\le Q}D(U_i).
\qquad (5)
```

At step $i$ allow the full address and table product on the internal edges of $`U_i`$. Alice fixes the earlier internal addresses to saved rows, all other exterior and crossing addresses to zero. Each component outside $`U_i`$ has an edge into it. Solve all exterior vertex equations by a spanning tree rooted at that edge, setting other noninternal edges to zero and working leaves first, ending with the chosen crossing edge. Bob uses equal entries for every such fixed value. All his exterior ports are one. Absorb the crossing bits into the charge on $`U_i`$, which is odd by summing the exterior equations. The public host charge has been the same throughout, even when the charged vertex lies outside every active set.

Leave active ports raw. At earlier vertices set both images equal to the saved Alice tuple indicators, lowering Bob. At all remaining exterior vertices set both to all ones, raising Alice. Both operations are legal by the closures. The positive image depends on the active address alone, the negative on the active table alone. Every directed difference certifies a defective active vertex, including at vertices with crossing addresses. Here a port is always a full four-bit tuple on the host.

Let $`b(z)`$ be the word of the $j$ NOT outputs on input $z$ in topological order. Increasing $z$ weakly decreases this word lexicographically by monotonicity before the first different NOT. Given a fixed word $a$, replace **every use** of each NOT by its proposed bit. Keep the cut inputs $`p_d`$ and the cut output as the initial tail. For $`d=j,\ldots,1`$ replace the tail by its OR with $`p_d`$ for $`a_d=1`$, and its AND with $`p_d`$ otherwise. Before a first mismatch the corresponding guards pass the tail, and the first mismatch forces $`a_d`$. The resulting monotone circuit accepts $`b(z)\lt a`$, rejects $`b(z)\gt a`$ and gives the original output on equality. It uses at most $`s-j`$ old binary gates, still shared, and $j$ new ones.

Begin at the zero word. Maintain $`b(z)\ge a`$ for all current negatives. If all current positives have $`b(z)\le a`$, this comparison separates. Otherwise save a positive row with larger word and raise $a$ to that word. Every later negative is below the saved positive, since its earlier indicators coincide and all future exterior ports on the saved positive were one. This proves the invariant and allows at most $`2^j-1`$ increases. One step succeeds, also for $`k=0`$.

Use one rectangle per gate or input of the successful monotone cone where the left value is one and the right value zero. At OR the left one comes from some child and at AND the right zero does. The root covers the full active product, constants yield empty rectangles, and each nonempty input sink decodes by its vertex. With $`g\le s`$ reachable binary gates there are at most $`g+1`$ distinct reachable input or constant nodes by counting incoming wires in the connected cone. This proves (5), including direct outputs. Choosing a successful step and saved rows is existential and does not charge or unroll a circuit per step.

## All scales on that host

Each of the $`16v`$ ports is necessary even with unrestricted NOTs. For a specified port extend its tuple to a global address word. Choose edge values with that vertex the sole defect, possible by the same even-boundary argument on the connected host. Bob repeats these values in both entries, so his ports are one everywhere except at that vertex. Removing the specified port from Alice's raw positive gives a negative below Bob. This pair differs in just that bit. Counting wires again, with unary gates contributing one incoming wire each, gives at least $`16v-1`$ **binary** gates.

Take $`t=\lfloor\rho n/Q\rfloor`$. If $`t\ge\lceil\log_2 n\rceil`$, there are at least $Q$ disjoint sets of that size, hence as many induced hard pieces. For $`k=0`$ one may even take the entire skeleton. By (4) and (5) we have $`\log_2(2C_k+1)\gt \lambda t/768-2`$. Here $`t\ge\rho n/(2Q)`$ and $`n\ge v/(20A)`$ eventually. The logarithmic threshold absorbs the additive two uniformly. Otherwise

```math
v/Q\le(20A/\rho)(\rho n/Q)\lt(20A/\rho)\lceil\log_2 n\rceil,
```

so port sensitivity pays the entire required bound. This also handles $`Q\gt n`$. Taking the maximum with the port bound in both cases proves (1). In particular polynomial size requires $`k\ge\log_2 v-\log_2\log_2 v-O(1)`$ for any fixed polynomial cap.

This is a family chosen before the budget, with possibly very small absolute constants. It leaves the analogous linear exponent on arbitrary supplied expanders open. The full cycles, tuples and trivalent trees deliberately introduce short cycles. In fact at a reserved socket four tuples differing on its two coordinates give a cycle through four distinct cell trees, of bounded length for fixed $q$. There is no conclusion for high girth, for unrestricted separators beyond the displayed lower bound or for a general complexity class. The combined implication awaits independent review.
