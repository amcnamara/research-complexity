# The same matching graph can require linear or exponential shared witness cost

RED · [Redesign](../../../../../../OBLIGATIONS.md) · Candidate counterexample · [Rank proof](rank.md) · [Finite checks](checks.py)

**Finding.** Two linear maps on the same small bipartite perfect matching lift give exactly the same sum $P+A$. Even the optimizing labels agree, with multiplicities, at every signed score. When all third products are visible, the [R2](../../../../../../SECOND-LOOK.md) cost of common affine witnesses is linear for one map and exponential for the other. For the latter, hiding just the first third product reduces the cost to linear even with all the others present. The exponential cost occurs with integral vertices, a unique path at every sum vertex and no dispensable path inequality.

Use the [rank note's convention](rank.md) throughout. For a specified map $\pi:Y\to P+A$, $K$ minimizes $\sum_i(f_i+1)$ over common polyhedral domains covering $A$, with $f_i$ inequalities on domain $i$. Each vertex $p$ of $P$ gets its own affine rule on each domain lifting the translation $a\mapsto p+a$ into $Y$. Arbitrary extra common coordinates, choices of pieces and equations are allowed. This asks for witnesses throughout the summand and permits different rules for every vertex. The input to each rule represents a summand point. An optimizer list instead asks which points win for given scores.

## A face with independent exits

Let $m$ be a positive multiple of four in the [mixed experiment](../../../../EXPERIMENT.md). Keep third products at positions $J\subseteq [m]$, and the first two everywhere. Forbid all internal matching edges. Each port of bit $i$ can exit to $i$ or to its cyclic successor, and each center must exit to label one. Give each forbidden indicator score $-1$ and all others zero. The maximum is zero. The resulting face is the product of $m$ independent blocks. In each block write

```math
p(b,u)=(b,u_1,u_2,u_3,z_1,z_2,z_3),\qquad z_j=b u_j,
```

omitting $z_3$ outside $J$. Here $u_j$ is the own-exit flag. There are sixteen distinct choices, all vertices by the binary singles. The face $P$ in these coordinates retains all allowed port interactions, including arbitrary signed third terms. The missing exit indicators are complements, constants or zeros. The full affine reconstruction adds constants once on $P$ and uses just its linear part on added vectors. This is a face test. Row pairs and general competition among exits are outside it.

For any integer $M\ge 1$, let $A$ be a box of segments in the product coordinates. Its endpoint label in one block is

```math
a(s,t)=M s\, e_{z_1}+M t\,e_{z_3},\qquad s,t\in\{0,1\}.
```

Discard the second term if the coordinate is hidden. These directions vary **inside** the span of differences of $P$ since $p(1,\mathbf e_j)-p(1,0)-p(0,\mathbf e_j)+p(0,0)=e_{z_j}$ for the unit exit vector $\mathbf e_j$. In the two coordinates $(b-z_j,z_j)$ each such segment is exactly the [paired segment](../../../../../../PROBES.md) translated by $(-M,0)$. The two copies of $b$ can share the same input. Define $B=P+A$.

Every combined label $(b,u,s,t)$ with visible $t$ is exposed. Set the four unary coefficients to $+3$ for a desired one and $-3$ for zero, the $z_1,z_3$ coefficients to $2s-1,2t-1$ on visible coordinates, and the $z_2$ coefficient to zero. Any mismatches lose at least three on the unaries and can gain at most two on the product terms of $P$ in total. The segment choices independently have strict gaps at least $M$. This works without any condition on $M$ beyond positivity. With hidden $t$ only that label is lost.

## Two observations of the same lift

Let $Y$ be unit nonnegative path flow through $m$ layers of transitions, starting in state zero. Each intermediate layer has states zero and one. Each available state $q$ has 64 arcs indexed by the six bits $(b,u_1,u_2,u_3,s,e)$. The next state is $q\oplus e$. Merge both final destinations into the sink, retaining the labeled arcs. Flows are convex mixtures of paths by following positive arcs and subtracting their minimum repeatedly. On each arc report $p(b,u)+a(s,t)$ in that block by either convention

```math
\begin{aligned}
\pi_0 &: \quad t=e,\\[0pt]
\pi_1 &: \quad t=e\oplus (b s).
\end{aligned}
```

These are fixed linear observations of arc flows. All label arithmetic is done when printing the map. For either convention an arbitrary label sequence determines each switch $e$ and hence a path. A hidden $t$ gives two choices in its layer. Thus each visible combined label has exactly $2^{m-\lvert J\rvert}$ paths for either observation. Both images are $B$.

For every real direction $w$, all maximizing combined labels are precisely the Cartesian product of maximizing $P$ labels and maximizing $A$ labels, since their scores add and choices are independent. Their convex hull gives the entire exposed face after addition. Reading the $P$ label separately recovers exactly all original maximizing responses. Equivalently subtract the **same** $A$ label from its combined response. Subtracting unrelated tied points can introduce spurious responses. No genericity or perturbation of ties is used.

At full visibility every path is the sole lift of an exposed vertex. Even deleting one nonnegativity inequality from the stated flow system enlarges its image. Take a path through the offending arc and replace its unit flow there by $-1$ and flow two on a parallel arc with the same switch and flipped $u_2$. Flow equations still hold. The reported $u_2$ is now outside $[0,1]$. This argument concerns the original flow inequalities, before any graph subdivisions.

## Exact cost on every mask

Let $k$ be the length of the initial uninterrupted run of visible third products. If the first is hidden then $k=0$. For all positive integer $M$,

```math
K(\pi_0)=\Theta(m),\qquad
K(\pi_1)=\Theta(m+2^k).
```

Both costs are at least $m$ because the summand has dimension $m+\lvert J\rvert$. A finite cover by affine images must have one image of full relative dimension, and its dimension is at most its inequality count by the slack argument in the [rank note](rank.md).

**Lower bound for the second map.** Use the first $h$ positions for any $1\le h\le k$. Index rows by $h$ bits $x$, setting $b_i=x_i$, all own exits zero and remaining bits zero. Columns are $h$ bits $s$ on the first segments, with all remaining segment choices zero. A preimage of the column in any common domain must serve every row. Every path in a witness for the required sum has the forced visible labels there. Its state after $h$ steps is $\bigoplus_{i=1}^{h} x_i s_i$. Read the signed state mass, state zero minus state one. Even at the sink this is a linear functional of the last incoming arcs, using the state before merging. Its table is

```math
T_{xs}=(-1)^{\sum_{i=1}^{h}x_i s_i}.
```

The [feature bound](rank.md) gives $K\ge 2^h$. Taking $h=k$ proves the claim for positive $k$.

**Upper bound for the first map.** Use a common two-state unit flow on letters $(s,t)$ with switch $t$ and output $a(s,t)$. For a given $P$ vertex, insert its fixed $(b,u)$ into each arc and set unused arcs to zero. This is a single affine rule on one domain with at most $4(2m-1)$ inequalities.

**Upper bound for the second map.** The following common domain records more information only until the first hidden third product.

1. In the first $k$ steps keep the prefix of $s$ and the parity of the $t$ prefix. Branch on all four $(s,t)$ choices per state. Report $a$ as above. For a fixed vertex the physical state at every prefix equals its recorded parity XOR the dot product modulo two of the recorded $s$ prefix with the corresponding bits $b$. Route each domain arc to its determined physical arc, adding coincident flows. Merge at the end if $k=m$.
2. If $k\lt m$, at step $k+1$ choose $s$ from each recorded state and merge into one domain state. Send half of each arc flow through each switch from its determined physical source. Both switches report the same visible coordinates. Now each physical state receives mass one half.
3. At each remaining step the domain needs only one state and four letter choices. Send half of each letter flow from each physical state with switch $t\oplus (b s)$. Each switch permutes the states, so the incoming distribution stays uniform until the sink.

These are linear rules on **all fractional flows**. The domain covers $A$ because it accepts every visible letter sequence and only their convex mixtures. Its inequality count is at most $8(2^k-1)+4\cdot 2^k+4m$, using at most twice the number of binary prefixes as states at each depth. The factor one half is exact. No sampled choices are required.

In particular a graph order with its only hidden coordinate first costs $\Theta(m)$. With that same hidden coordinate last, permuting the layers and routing labels back costs $\Theta(2^{m-1})$ for $\pi_1$. The visible objective set and the multiplicities remain identical.

## Matching, common addition and coordinate controls

**Actual perfect matchings.** The network has $2m$ vertices and $D=64(2m-1)$ arcs. Subdivide every arc once. Make a left and right copy of every vertex, use a left-to-right edge for each directed arc, put diagonals at internal vertices only and force the edge from sink left to source right. This simple bipartite graph has $2(2m+D)$ vertices and $3D+2m-1$ edges. A perfect matching follows a source-sink path and uses diagonals elsewhere, since no other directed cycle exists after removing the forced edge. Fractionally, each diagonal carries one minus the throughput, and the two halves of a subdivided arc have equal weight. Every unit flow has throughput at most one by path decomposition. The two lifts are affinely equivalent, preserving the witness bounds. The same graph carries both linear observations.

One can take **the target itself** to have full matching edge coordinates. Use $m$ disjoint selectors, each obtained by the same construction on sixteen parallel arcs from source to sink, one per $(b,u)$. Each has 36 vertices and 49 edges. Let $v(b,u)$ be its matching vector. A linear readout of the sixteen first-half edges recovers $p(b,u)$. For segment $j$ use the signed edge direction

```math
d_j=v(1,\mathbf e_j)-v(1,0)-v(0,\mathbf e_j)+v(0,0)
```

where $\mathbf e_j$ is a unit exit vector. It reads out to $e_{z_j}$. Replace $p$ by $v$ and segment axes by $d_j$ on the same arcs, omitting the corresponding segment when hidden. Exposing scores pull back, so all forced labels and the rank bound persist. The upper rules reproduce these vectors as well. Arbitrary signed edge scores, including those outside the image of the pullback, still split over the two independent labels. This is a family of exact matching polytopes on explicit sparse graphs. No assertion on every complete graph is needed.

**Adding the same box.** Keep all three products in $P$. Start with just the first segments in $A$ and $B$, suppressing only the $M t$ term everywhere. Even with $\pi_1$, the first-step split now works and $K=\Theta(m)$. Add the box of third segments to both sides. Its ordinary lift uses $2m$ inequalities. The same physical graph with its newly active output term now has $K\ge 2^m$ under $\pi_1$, and still has linear cost under $\pi_0$. The difference of supports and every tied $P$ label survive.

The **way** the common addition is implemented matters. For a literal product of lifts, append the new box coordinates to the domain and copy them identically to the output lift. This increases the one-domain certificate above by just $2m$ inequalities. The exponential increase concerns a different presentation of the same sum. It cannot be inferred from common addition alone. Removing both boxes leaves $`A=\{0\}`$ with cost one. Here the summands are printed explicitly and can be discarded by projecting each layer to its $(b,u)$ labels, using one simplex per block. This gives no general factor-removal procedure.

**Optimizer lists.** In the translated paired coordinates, give weight one to one member of each pair and zero to the other. All $2^d$ corners are required for exact optimization on $A$, where $d=m+\lvert J\rvert$. Two different weights give combined deficit at least $M$ at any single proposed point on a pair where they disagree. As $h_P$ on each such weight is at most $d$, the [approximate list](../../../../../../PROBES.md) bound with allowance $(\alpha-1)h_P$ still requires all corners for $M\gt 2(\alpha-1)d$. Both maps have the same lists. At full visibility even the linear-cost presentation therefore has exponentially large lists. This test depends only on the given box and score family.

**Product and XOR.** On each retained pair change $z_j$ to $b+u_j-2z_j$ keeping the singles. The inverse divides the corresponding signed sum by two. Apply the linear map to both summands and the target simultaneously. Auxiliary coordinates off the binary hull need not be bits. Pulling objectives back by the transpose preserves all ties and values. Positive doubling clears any denominator, with thresholds doubled too. Composing the common domain outputs with this invertible map, or its inverse, preserves $K$ exactly. Changing which arc reports which $t$ is a different operation. It changes the fibers of the presentation while leaving its image fixed.

## Resources and decision

* All choices of graphs and observations precede the objective. The box uses $2d$ inequalities. The two flow observations use the same $D$ nonnegativities, flow equations and a constant number of nonzero output entries per arc. Graphs and sparse maps use $O(m(\log(m+1)+\log(M+1)))$ bits and can be printed in that many bit operations with sequential numbering. Dense blocks cost $O(m^2(1+\log(M+1)))$ bits. In the original experiment there are $O(m^2)$ indicators including row pairs and exits. Printing the face and the affine substitutions with indices costs $O(m^2\log(m+1))$ bits. The face is imposed before arbitrary scores.
* With $L$-bit signed scores on the reduced face, arc prices take $O(L+\log(M+1))$ bits. Total scores use another $O(\log(m+1))$ bits, also enough for accumulating scores in the full face substitution. Printing prices needs a constant number of integer additions and multiplications per arc after substitution. The common domains above require $O(m+2^k)$ arcs for $\pi_1$ and $O(m)$ for $\pi_0$. Sparse rules for a supplied vertex use a constant number of entries per arc of magnitudes one or one half. Their generators can compute prefix parities incrementally. Including state identifiers and output maps costs $O((m+2^k)(k+\log(m+1)+\log(M+1)))$ bits for the former and the analogous linear graph bound for the latter. The rule for a vertex is generated from that vertex. An explicit list of all vertex rules is not charged by R2.
* **Vertex-dependent domains escape even with the lift fixed.** Given the $4m$ vertex bits, restrict $Y$ to arcs with just those $(b,u)$ labels. Project the remaining letters to $a(s,t)$ and use the identity as witness. This covers exactly $A$ with $O(m)$ inequalities and zeroing equations, uniformly for every vertex. One short description of these row-dependent restrictions does not provide common columns. This is the precise missing step in passing from inexpensive individual witnesses to a common affine rule system.

**Recommendation for BRIDGE, RED and CROSS.** Retire any transfer from a large common witness cost on one lift to an intrinsic price of the pair, even for irredundant integral path presentations with bijective vertices. Also retire the number of visible third interactions alone as a predictor of that cost. Require either a bound across redesigns or a priced conversion preserving the observable that forces the table. [R2](../../../../../../SECOND-LOOK.md) itself survives. The target here has a small ordinary formulation, so its implication can be weak. Nothing here rules out a lower bound minimized over all lifts or handles competing row pairs in unrestricted three-port instances.

## Replay and status

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/redesign-control/checks.py`. It checks 5,832 signed block scores at scales one and seventeen, including 4,914 with ties, both observation multisets and XOR pullback. It checks mixed differences on 49 matching edges and enumerates 64 and 4,096 perfect matchings for one and two layers. For four blocks it checks 54,016 endpoint flow and error cases across all sixteen masks, plus Gram identities up to seven bits. Small layer counts are local controls. The general claims above are hand deductions using the [partially formalized rank lemma](rank.md), without independent review.

The path construction uses the standard layered automaton idea in [Fiorini and Pashkovich, Proposition 1](https://arxiv.org/pdf/1306.3119v1#page=6). The proof here includes the projection, matching conversion and witness comparison. The earlier [common rules test](../../../../../../SECOND-LOOK.md) used matching via an ordinary lower bound and a virtual upper premise. The present separation needs neither premise. Priority is open.
