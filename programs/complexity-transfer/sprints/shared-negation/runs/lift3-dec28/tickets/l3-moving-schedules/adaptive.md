# A simultaneous interval test for the actual scalar

**Candidate for reuse.** Use the [comparison, costs and residual](fusion.md) and [two coupled sweeps](../l3-many-levels/switches.md) through `0079027df0c55f4d355b505175fe9be5f99a1d14`. Allow even the logical edge count to vary inside the same physical piece. Prepare the sites below before the monotone scalar $B$ is given. The schedule can then depend on $B$, once for **all** times. $B$ can read everything in common, at arbitrary depth. We use its actual height $H$ on positive chains.

For $`h=\ell`$ or $`h=\sqrt\ell`$, take $`H=O(P/h)`$. If the grid loses at least $`\epsilon P`$ levels for fixed $`\epsilon\gt0`$, then on a linear scale piece there must be a positive density of trials with the following property. **One cut of the scalar for the trial separates every positive setting of $`\Omega(h)`$ optional routes from every deletion setting on those routes.** The choices on the two sides may differ arbitrarily. We give the distribution below. We also prove an exclusion when only a sparse selection of counts admits easy descriptions of changes. We do not charge the subsets as distinct gates.

## Varying a linear number of routes in place

Use the [localized pieces](../l3-many-levels/switches.md#tests-in-disjoint-rank-groups) and [switch installation](../l3-observation-height/installation.md) at `8c2d4153be33dd8b698a969d387994443207328f`. On scale $t$ obtain an expanding routed graph on $`R_*=\Theta(t)`$ representatives, together with $`M=\Theta(t)`$ extra routed edges forming a matching on the same representatives. Use the whole union for reserving disjoint complete rank groups, labels and all leaf sites. An arbitrary subset of the matching can be active.

Indeed with $r$ clusters split the original $`2^{14}r`$ walks into two independent equal batches. For **any two disjoint** cluster sets of size at least $r/4$ each, the directed crossing probability is at least $1/512$ by the same norm estimate. In each batch the mean is at least $16r$. The probability of fewer than $8r$ hits is at most $`\exp(-2r)`$. There are at most $`3^r`$ ordered pairs of sets and just two batches. Thus all the crossing bounds hold with probability tending to one. The original deletion estimates for collisions and saturated clusters apply to the union, costing less than $r$ for some such draw. Erase loops. Exclusions from earlier pieces cost at most another $r$ routes by the same averaging, reducing the fixed maximum scale constant $\gamma$ if necessary.

Prune the **first** batch for expansion one. The $6r$ crossings left on balanced cuts suffice to prevent the removed union from reaching $r/4$ clusters, as in the installation. On the survivors choose two disjoint sets each of $`\lceil r/4\rceil`$ clusters. At least $6r$ second-batch edges survive between them. A greedy matching has linear size since the joint maximum degree is at most $`2^{40}`$. Congestion and all bank bounds hold for the union. Use just the simultaneous routing certificate, leaving unused routes idle. The application uses expansion, degree and channel bounds of each retained system.

Choose the first graph's local rows with **no** short supported nonzero word even before pins. For each connected $J$ of $`j\le R_*/2`$ representatives let the bad event be a nonzero dual word touching exactly $J$. It depends only on the draws there and has probability at most $`2^{-2044j}`$ by the installation. Give it bound $`x_J=2^{-100j}`$. The sum of the bounds of all events meeting $J$ is at most

```math
 j\sum_{k\ge1}(2^{40})^{2k-2}2^{-100k}\le j/4.
```

Induct on the number of other events conditioned absent. First condition on those disjoint from $J$, which do not affect its probability. The extra conditional probability of avoiding the neighbors is at least the product of their $`1-x_I`$, by exposing them in order and using the shorter conditional bounds. This product is at least $`\exp(-j/2)`$ since $`\ln(1-x)\ge-2x`$ here. Dividing the original bound by this lower bound gives at most $x_J$. All conditioning events have positive probability by the same product argument. This proves simultaneous avoidance. A disconnected short support would have a connected component violating it.

Write $A_v$ for the first local row span at representative $v$, $U_0$ for the sums of its contributions and $`C_0=U_0^\perp`$. Choose the original independent switch positions. Each extra edge has $`b_0=2^{12}`$ coordinates. Give one half to each end. With $c_v$ a new freely chosen vector on the half assigned to $v$, use contributions

```math
 (u_v+D_vc_v,\ c_v,\ 0),\qquad u_v\in A_v .
```

The last two blocks are written in local order, with the opposite half forced zero. $D_v$ is any fixed linear map into the old incident coordinates. These are possible local draws, keeping old rows padded with zeros and adding exactly $`b_0/2`$ new rows per new incident edge. If $c$ collects the assigned halves and $D$ sums their old contributions, the new space and dual are

```math
 U'=\{(u+Dc,c):u\in U_0\},\qquad
 (U')^\perp=\{(a,D^{\mathsf T}a):a\in C_0\}. \qquad (8)
```

Thus no nonzero dual word has smaller touched set or weight than its old restriction. The same independent switch units extended by zero work. Uniform marginals, solvability on small groups even with switches closed, and the closure orientations follow as in the installation. The number of logical coordinates increases by $b_0$ per edge.

On the physical graph an old basis equation $`H_vu_v=0`$ becomes $`H_va_v=H_vD_vc_v`$ for the old-coordinate contribution $a_v$. Append coefficients at fresh tuple leaves of the **same** parity trees. Use new parity trees for the zero half pins and the new sender and receiver equations. Each old copy tree retains all its destinations. Reserve the maximal new wiring in advance. On unused sites use the singleton zero word, including at idle coefficient leaves. The matching and dedicated labels let each extra edge be turned on independently. No earlier tuple equality acquires a third varying incidence. At fixed layout all ports remain constants, literals of single parameter bits or the original switches.

## Coupling and one schedule

Draw the old parameter $y$ on the moving coset or the fixed space as in the parent, with the same permutation and step conventions. Draw all optional bits $c$ uniformly and independently. On any active subset use $`(y+Dc,c)`$ restricted to its own extra columns, taking omitted columns to contribute zero. This has the correct law by (8). Extend one old solution using the displayed local contributions, without changing the values at switches. For the fixed law use the all-closed solution.

Choose one uniform assignment $\sigma$ to all internal edges of the entire piece. At each layout translate by $\sigma$ plus its chosen solution on those edges. Conditioned on each old and new parameter word this is exactly uniform independent translation in that layout. Its starting row is always $\sigma$, with exterior bits zero. In a fixed sweep this same solution works for every switch prefix. Take draws independently by piece.

On each vertex the translated upper list is its $\sigma$ star plus the space of allowed differences. These spaces only grow with the optional subset. Old equations retain their parity directions including on formerly unused leaves. Old copies do not change. Other old singletons become a translated list containing their $\sigma$ star. At a moving deletion the old permission incidence is fixed opposite to the $\sigma$ bit, and at a fixed deletion to the $\sigma$ bit. These deleted lists also nest across subsets. Thus we have pointwise inclusion of the upper words, and separately of the deleted words. This coupling compares probabilities across layouts. It does not identify translations between moving and fixed trials in the definition of discrepancy.

Keep the [parent timing](../l3-many-levels/switches.md#timing-and-laws) on the reserved groups, with minimum scale $`b\ge\lceil\ell^2\rceil`$ and $b=o(P)$. Use the [residual pin](fusion.md#a-sweep-wholly-inside-the-remaining-promise) when desired. All upper words lie in the positive closure, moving deletions in the negative and fixed deletions in the positive, also inside the residual with the pin. At time $`q\in Q_j`$, hold other pieces at their actual layouts, independently of the choice in piece $j$. Order the optional edges of piece $j$ once, in any order. Write $p_s,z_s$ for the **same** scalar on the upper and deleted words with the first $s$ edges, $`0\le s\le M_j`$. Both sequences are weakly increasing. The $p_s$ chain costs at most $H-1$ strict rises under either law, and the $z_s$ chain has that bound under the fixed law.

Take an integer $d\ge1$. Independently per piece with $`M_j\ge 2d`$, draw $r$ uniformly from $`0,\ldots,M_j-d`$ and use $`r+d`$ as the actual number of optional edges. Use all edges on shorter pieces. These choices precede the trial randomness. At a moving trial,

```math
 [p_{r+d}\gt z_{r+d}]
 \le [p_r\gt z_{r+d}]+[p_{r+d}\gt p_r]. \qquad (9)
```

The expected second term is at most $`d(H-1)/(M_j-d+1)`$ since each rise belongs to at most $d$ intervals. The first term certifies, by monotonicity, **one** cut separating every upper word from every deletion as the two sets of middle edges range independently over the $`2^d`$ possibilities. Denote this event by $G_q$ and give it probability zero on shorter pieces.

Write $\Delta_q$ for the parent average positive part of the difference of conditional change probabilities, conditioning also on the actual layout. It is bounded by the moving probability. Summing (9), using $`|Q_j|=O(t_j)`$, $`M_j=\Theta(t_j)`$ and averaging over complete schedules, gives

```math
 \mathbb E_{\rm schedule}\sum_{q\lt T}\Delta_q
 \le \sum_{q\lt T}\Pr_{\rm moving,schedule}(G_q)+O(E),
 \qquad E=\sum_j\min(t_j,Hd)
 =O\left(Hd\left(1+\log_+\frac{P}{Hd}\right)\right). \qquad (10)
```

Here $`\log_+x=\max(0,\log_2 x)`$. Short pieces cost $O(d)$ altogether. The final estimate sums the geometric scales below $Hd$ and bounds each larger scale by $Hd$. At least one **single** schedule has total discrepancy no larger than the right side. This expectation permits arbitrary overlap of the scalar's reads across all pieces.

By [the parent order bound (14)](../l3-many-levels/switches.md#the-change-event-and-the-necessary-discrepancy), fractional loss forces a linear left side. Choose $`d=\lfloor c h\rfloor`$ with $`c\gt0`$ sufficiently small depending on the loss and height constants. Then the error divided by $P$ is at most $`O(c(1+\log(1/c)))`$. Hence a linear sum of the probabilities of $G_q$ is necessary. Scales smaller than $\eta P$ account for at most $O(\eta P)$ times. For small fixed $\eta$ only a bounded number of scales remain, giving the stated positive density on one linear piece. The cut may depend on the trial. If $d=o(h)$ and the probability sum is $o(P)$, (10) instead yields the requested sublinear schedule.

## Only one easy change test per interval

Here is a sufficient exclusion for the actual joint event. For each such interval allow one intermediate subset $s$ between its endpoints, no longer necessarily a prefix. Choose it using the scalar, layouts, time, other pieces' words, permutation and step, **before** the active translation, parameter or row. Suppose at this choice conditional moving change probability exceeds fixed change probability by at most $\delta$ on average in positive part over the uniform translation. Allow a different choice for each time and background. No bounds are imposed at the other subsets.

Let $m_s,f_s$ denote these moving and fixed change probabilities after averaging the active parameters and translation. Pointwise in the respective couplings,

```math
\begin{aligned}
 [p_{r+d}\gt z_{r+d}]_{\rm moving}
 &\le [p_s\gt z_s]_{\rm moving}+[p_{r+d}\gt p_r]_{\rm moving},\\[0pt]
 [p_s\gt z_s]_{\rm fixed}
 &\le [p_{r+d}\gt z_{r+d}]_{\rm fixed}+[z_{r+d}\gt z_r]_{\rm fixed}.
\end{aligned}
```

Both drift terms are on positive chains. The first inequality follows from (9) and the common cut. The second follows because $`p_{r+d}\ge p_s`$ and $`z_s\ge z_r`$. Use $`m_s\le f_s+\delta`$ between the two estimates. The top fixed probabilities are now for **one actual schedule**, so [the parent two-chain charge (13)](../l3-many-levels/switches.md#two-chains-pay-for-all-scales) bounds their sum by $O(H)$. Thus

```math
 \min_{\rm schedule}\sum_q\Delta_q
 \le \delta T+O(H+E),\qquad F_0-F(A)\le O(b+\delta T+H+E). \qquad (11)
```

This applies also with a sum of individual expected errors in place of $\delta T$. In particular, $d=o(h)$ and $\delta=o(1)$ rule out fractional loss. As before $A$ can be any monotone side observation determined by the scalar and exact rank, with the arbitrary supplied-code decoder.

For instance, at just one available subset per interval, assume the joint change on $y'$ in (8) for each fixed translation has a real polynomial approximation of error $\rho=o(1)$ and degree at most the installation's independence order. The cosets have identical polynomial means so $\delta=2\rho$ suffices. Or use polynomial-size fixed-depth AND, OR and NOT descriptions of the change on these restrictions, taking the minimum scale $`b=\lceil\ell^K\rceil`$ for sufficiently large fixed $K$ as in the [parent application](../l3-many-levels/switches.md#the-change-event-and-the-necessary-discrepancy) of [Harsha and Srinivasan v2, Corollary 14](https://arxiv.org/pdf/1604.08121v2#page=8). This gives $\delta=2/P$. One such count every $`\lfloor\sqrt h\rfloor`$ consecutive counts suffices even if all other counts have unrestricted tests. The favorable count may change with the switch and background. Buying separate minimal discrepancies at each time without the drift bounds would not prove (11).

By (5) in [the conversion](fusion.md#grid-activated-switches-and-literal-costs), the derived positive scalar of a cheap whole or residual decision with $`2^k=O(P/h)`$ **cannot** satisfy this sparse condition. Its actual positive price fits $P^9$ from the signed $P^8$ cap, or $P^8$ with the stated slack. No claim is made that circuit size forces the condition. The persistent-cut conclusion itself can hold for a scalar of zero grid loss.

[Adaptive.lean](Adaptive.lean) checks the interval, cut and rise-count implications. [adaptive.py](adaptive.py) tests 4,096 small extensions, 110,592 projections and 20,480 deletion obstructions, 1,266 intervals, all 168 increasing Boolean functions on four bits and 91,875 joint fallback comparisons. It leaves the routing, coupling law, price and asymptotic consequences to the hand proof.
