# One layer of negated weighted comparisons

**SUPPORT · circuit · candidate hand result.** The polynomial-size lower bound improves from $`\Omega(P/\log^2 P)`$ for [arbitrary parallel NOTs](https://github.com/amcnamara/research-complexity/blob/1c24fffd0d411e7ca08f80817fd18daacab3ecef/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/layers.md) to $`\Omega(P/\log P)`$ if every negated producer is a nonnegative linear threshold of the ports. Weights, thresholds and supports can be unrelated, with unbounded precision. The global weight case also has a local obstruction on intervals of consecutive weights. This leaves a logarithmic gap to the linear upper bound and leaves the existence of a sublinear solution open.

## Model and estimate

Fix $`\alpha\gt0`$. Take **any** sufficiently large simple four-regular undirected graph of order $v$ with edge expansion at least $`\alpha`$ up to half the order, and one charged vertex anywhere. In fact any odd-total charge works. For every vertex use its 16 ports indexed by tuples of incident edge addresses in $`\{0,1\}`$. Accept every word containing the matching tuple at each vertex of some global address assignment. Reject every word supported on tuples at which some fixed system of two-entry edge tables gives the correct sum modulo two at the incident vertex. These are the upward and downward closures respectively. They are disjoint by summing the equations.

Write $P=16v$. Count the physical binary AND and OR gates and unary NOT gates once each, including producers and input negations. Sharing, wires, depth, constants and inputs are free. Take deterministic circuits correct on both closed sets with arbitrary behavior elsewhere. No directed path meets two NOTs. Each of the $k$ negated signals before inversion must agree on the full cube with some test

```math
g(x)=\left[\sum_{i=1}^P w_i x_i\ge\theta\right],
\qquad w_i\ge0.
```

All monotone postprocessing is allowed, including direct access to the original ports. The proof also works if these $k$ tests are supplied for free apart from their NOTs.

There are positive constants $`c_0,c_1,c_2`$ and an order threshold depending only on the expansion and fixed source parameters below. For every sufficiently large multiple of six $`t\le c_0 v^{1/10}`$, the complete physical size $s$ satisfies

```math
24k\ \ge\ J=\left\lfloor c_1 v/m\right\rfloor
\quad\text{or}\quad s\ge 2^{c_2 t},
\qquad m=tq^3+q^2,\qquad q=2^{32784}. \qquad (1)
```

In particular for **every fixed** $`a\gt0`$, at $`s\le P^a`$ choose $t$ rounded up to a multiple of six from $`(a+1)\log_2(P)/c_2`$. Then $`k=\Omega_{\alpha,a}(P/\log P)`$. Equivalently $`k=o(P/\log P)`$ in this class forces superpolynomial size. This is a lower bound for separation itself. The exact $P$ parallel NOTs for the vector of input complements in the cited control apply to a different output requirement.

## Source used for one block

Use the [large-alphabet leaf estimate](https://github.com/amcnamara/research-complexity/blob/100fb5b6685812f1970da1feb6dd66f2931c09a4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/proof.md#quantitative-inputs-and-scope) and its [reviewed degree calculation](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md). Subdivide one edge of a suitable connected simple cubic graph on $t$ vertices. Charge only the new vertex $r$. On this graph $F$ use $q$ addresses and full $q$-bit tables per edge. The two sets of raw port words use exactly the rules above. There are $m$ ports. A monotone binary separator needs at least $`2^{c_2t}`$ gates.

More precisely, take the existence of the middle-shore bound $`\beta t`$ after subdivision with $`\beta=1/4096`$ from that calculation. Use McGuire's external [PCAll.lifting with its exhibited alphabet](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) and [tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83). The first gives rational polynomial calculus degree at most $`256\lceil\log_2(2D)\rceil`$ from a full-product rectangle DAG of size $D$ for the indexed vertex search. The second excludes degree $`\lceil\beta t/3\rceil-1`$. From a separator of $M$ binary monotone gates take one rectangle per reachable gate and input where the positive gives one and the negative zero. An OR has a one child on the positive, an AND a zero child on the negative, and each input reached yields a defective vertex. The full product starts at the root. Drop empty rectangles and bypass unary steps. Counting wires gives $`D\le 2M+1`$, including sinks. This is the only hardness premise. No general minor theorem on the host is used.

## Reusing the same connected regions

Use the [graph lemma](regions.md) for

```math
R=1+q|E(F)|=1+q(3t/2+1).
```

Take $`c_0`$ small enough to ensure $`R\le v^{1/10}`$. We may require **pairwise nonadjacent centers**. In that proof, just before random labeling, greedily take an independent set of at least a $`1/5`$ fraction of the branch vertices and retain only their trees. They still number $`\Omega(v)`$ with maximum tile incidence $`O(L)`$, so the same proof works with a smaller constant. Denote the resulting minimum number of centers for any region triple by a lower bound $`c v/R^3`$.

Reserve one region with label $z$. Each block uses a bijection of all pairs $`(e,h)`$ of an edge of $F$ and one of its $q$ addresses onto the other regions. Each port of $F$ asks for one center at the triple of its incident pairs, adding $z$ as the third member at $r$. These are distinct labels. Within a block two different ports cannot ask for the same triple, by simplicity and the incident edge sets of $F$.

We may allocate all $J$ blocks with **distinct centers**. Indeed take independent uniform bijections per block. A triple excluding $z$ has expected load $`Jtq^3/\binom{R-1}{3}`$, and a triple containing it has expected load $`Jq^2/\binom{R-1}{2}`$. Both are $`O(c_1v/R^3)`$ since $`Rq^2=O(m)`$. Take $`c_1`$ small enough to make each at most $`c v/(2R^3)`$. For each triple the variance is at most the mean by independence across blocks. Chebyshev and a union bound give probability $`O(R^6/v)=o(1)`$ of exceeding any capacity. Fix a successful allocation. All blocks share the regions. Only **one** block will vary in an actual restriction.

## A common word with two available ports at each center

Take a spanning tree inside each region. Select all allocated arms, with an arm belonging to its endpoint region. Inside each region use just its tree edges. All other edges are unused. Temporarily place the single host charge at one vertex of region $z$. All tuple descriptions below initially use the original binary addresses.

* At every vertex other than an allocated center, set to one just the tuples with unused addresses zero and the sum of selected addresses equal to the temporary charge modulo two. All selected incidences at that vertex belong to one region if there are any. This includes the internal vertices of the arms.
* At every allocated center order the three arms first and its unused fourth edge last. Include the tuple $0000$ always. Reserve the port $0001$ for optional padding and $1110$ for the variable of the block. All other ports stay zero.

For **any** subset of optional padding ports set them to one and call the resulting common word $B$. For a chosen block $j$, put its $m$ source bits on its variable ports, leaving all other variable ports zero. This is one constant-and-wire substitution on the whole source cube. Its extremes are $B$ and $`B\vee A_j`$, where $`A_j`$ is the indicator of all variable ports in the block.

**Positive check.** At exactly the centers indicated by a raw source positive, send address one along all three arms. Send zero on all other arms and unused edges. Each ordinary region receives an even number of ones from the arms, since the two endpoints of every old edge agree on its address. Region $z$ receives exactly one, at the selected center for $r$. Assign tree edges from leaves to root to achieve every temporary charge. The root works by the just-checked parity. This gives a raw host positive below the image, including at all other blocks, regardless of the padding.

**Negative check.** For raw source tables $b$, assign each ordinary region indexed in block $j$ by $`(e,h)`$ the bit $`b_e[h]`$ and assign region $z$ the bit one. Give every selected edge in a region with bit $u$ the table $`(0,u)`$. Unused tables are zero. At a noncenter with a permitted tuple the incident sum is zero for ordinary regions and agrees with the temporary charge in region $z$. Both the mandatory and padding ports at **all** centers give sum zero. At $1110$ in block $j$ the incident sum equals the old incident sum plus the old charge, so it vanishes whenever the raw negative enables that port. Other blocks have no variable port on. Thus the image is below a raw host negative.

Change to the required host charge by a fixed public edge mask of boundary the difference of the two charge vectors. It exists by the even sum and a spanning tree. Add each mask bit to both entries of its edge table. Every discrepancy is preserved. Finally we may independently relabel the two addresses on any edges, permuting tuple ports, positive addresses and the table indices consistently. Both inclusions persist. The substitution is increasing, so it takes the full source closures into the respective host closures as well.

The optional and mandatory positions are common to both sides. It would be invalid to leave all future blocks on for positive words and erase them on negatives. Those differences alone could allow a monotone answer.

## Counting weighted comparisons even with concentrated weights

Randomly and independently per block, with probability one half interchange the addresses on **all four incident edges of every center in that block**. The edge sets are disjoint by nonadjacency. At each center this exchanges the physical positions for $1110$ and $0001$, and moves $0000$ to $1111$. Elsewhere some tuple sets also change. The whole mandatory word may depend arbitrarily on the flips in the argument below. Write $`A_j,D_j`$ for the resulting variable and padding sets of block $j$, also viewed as indicators. Independently choose $p$ uniformly in $`[0,1/2]`$, then include each **whole** padding set $`D_j`$ independently with probability $p$. This fixes $B$. The same choices serve all tests.

Fix one threshold $g$. Call $j$ hit if $`g(B)=0`$ and $`g(B\vee A_j)=1`$. We show that the expected number of hits is at most 24. For any port set $S$ let $`w(S)`$ be its weight sum for this test. Sort the indices by nonincreasing

```math
u_j=\max\{w(A_j),w(D_j)\},
```

breaking ties deterministically. These maxima are fixed **before** the flips. Call an index good when its padding set has weight $`u_j`$ and is unselected. Conditional on $p$ these events are independent with probabilities at least $`1/4`$, including ties. With $`Z_h`$ the number good in the first $h$ indices, define

```math
T=\max_{0\le h\le J}(h-8Z_h).
```

Uniformly in $p$, $`\mathbb E T\le8`$. Indeed the increments are $+1$ or $-7$ and for $`r=9/8`$ one has $`3r/4+r^{-7}/4\le1`$. Hence the probability of reaching any integer level $`d\ge1`$ is at most $`r^{-d}`$. This follows by induction on the number of trials, conditioning on the first increment and using the same bound, trivially valid for levels at most zero. Sum over positive levels.

When $`g(B)=0`$ let $h$ count indices with $`u_j\ge\theta-w(B)`$. Every hit belongs to this prefix. Every good index in it is an unselected padding set whose addition would turn $g$ on. Let $N$ count all such pivotal unselected sets, taking zero if $`g(B)=1`$. Pointwise the number of hits is therefore at most $`8N+T`$. In particular no independence of the deficit from the flips or padding is assumed. The maximum over **all** prefixes is important here.

For fixed flips let $`f(p)=\mathbb E[g(B)\mid p,\text{flips}]`$. It is a polynomial. First give each padding set its own selection probability and differentiate the multilinear expectation in that probability. This gives the probability that adding that set changes the output with the other selections fixed at their product law, by monotonicity. Summing the partial derivatives on the diagonal gives

```math
\mathbb E[N\mid p,\text{flips}]=(1-p) f'(p),\qquad
\mathbb E[N\mid\text{flips}]
=2\int_0^{1/2}(1-p)f'(p)\,dp\le2.
```

This proves the bound $`8\cdot 2+8=24`$ on expected hits. Summing over the $k$ tests, if $`24k\lt J`$ there is one set of choices with a block hit by none. Every producer then has equal values at the two endpoints and is constant on the entire projected cube. Cut every NOT output to its resulting constant at all uses. The remaining binary gates, with the fixed substitution, give a monotone separator of the source pair of size at most $`s-k`$, even if the original producer gates were shared with the output. This proves (1). All randomness only proves existence of deterministic restrictions.

## Global weight intervals

Suppose each negated producer tests the global Hamming weight against an integer threshold, rounding a real threshold up if necessary. Fix the construction without flips. Write $b$ for the weight with padding and variable ports all off. The $Jm$ padding ports may be turned on **individually**. If $`s\lt 2^{c_2 t}`$ then for every integer $`0\le u\le Jm`$ at least one distinct threshold must fall in

```math
(b+u,\ b+u+m].
```

Otherwise every comparison is constant on a legal restriction with that padding, and the same extraction applies. Choosing $`u=0,m,\ldots,Jm`$ forces at least $`J+1`$ distinct thresholds. More precisely the raw source positives have exactly $`t+1`$ ones, so the lower endpoint may be raised to $`b+u+t+1`$ if only the positive continuation is used. All positives then see the same NOT outputs, while every negative has weight at most $`b+u+m`$, and hence sees those outputs or larger ones. Cutting to the positive constants can only decrease the output on negatives. The monotone continuation is the same circuit on the same input wires for both sides.

For an exact converse **criterion**, sort the distinct nonconstant thresholds into $`1\le d_1\lt\cdots\lt d_\ell\le P`$ and append $`d_0=0,d_{\ell+1}=P+1`$. A separator using only these comparisons yields a monotone separator of cost at most $s$ on each band $`[d_i,d_{i+1}-1]`$ by fixing the NOT outputs. Conversely, given a monotone separator of cost $`s_i`$ on each such band, conjoin its output with the lower weight test and the negated next test, and OR these results. All lower tests can be shared with the upper tests. Compute every needed weight test by prefix count recurrence using $`O(P^2)`$ binary gates in total. This uses $`\ell`$ parallel NOTs, with total size $`O(P^2+\sum_i s_i)`$. It suffices to check the legal parts of each band. Thus a sublinear number is equivalent to a partition into $`o(P)`$ bands with a common polynomial upper bound on their monotone costs. This need only give growing **average** width.

[Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) gives a sufficient bound of $`P^{d+O(1)}(s_0+1)`$ for width $d$ from an ordinary circuit of size $`s_0`$ for a total increasing extension. Apply it to the [polynomial-size span extension](../../../../../shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md#a-specified-total-extension). The criterion therefore gives $`\lceil(P+1)/d\rceil-1`$ comparisons at polynomial size for each fixed positive integer $d$. This does not give a single polynomial cap for unbounded $d$.

## Limits

The argument uses the one-layer restriction and the sum of fixed weights on a port set. A general monotone producer can react to which ports occur **together**. In fact for this family of projections, one OR over all allocated centers of all pairs of enabled ports there at Hamming distance three between their tuples is zero on every base and one when any block is fully added. Mandatory and padding tuples at the same center have distance one. The variable tuple is always at distance three from the mandatory one, also after any flips. This monotone producer costs $`O(P)`$ binary gates. It defeats the specific strategy of finding an entire projected cube on which every producer is constant. It is no separator. For example, any assignment of constant tables satisfying all but one vertex outside the centers yields a raw negative on which it is one, and a raw positive has only one tuple per vertex.

For arbitrary producers the [prior layer lower bound](../../reports/layers.md) remains available. Neither result rules out $`\Theta(P/\log P)`$ parallel NOTs at polynomial size. The sharper obstruction here reaches all nonnegative weighted tests regardless of support or coefficient ratio. Novelty, independent review and the underlying external release are separate from the hand deduction.
