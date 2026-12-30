# Which slots must carry the mixed values?

The support counts in [the overlap test](overlap.md) could include many coordinates that change while paying nothing. The following test permits reassigning signed payments to actual positive slots, including discarding any aggregate with zero effect. **At counting width, almost every tested row still needs order $`D\log D`$ independent active slots that serve at least $`n^{2-\epsilon}`$ selector and length pairs on average over traces**, for any fixed $`0\lt\epsilon\lt1`$. The averaging can instead concentrate on one trace. The exponent counts pairs of categories. The inequality budget counts each slot once.

## A matrix of price changes from actual slack rows

Fix any probability distribution on a finite list of [outer boundaries](overlap.md#the-layout), for instance uniform on the separated family. For each $`\alpha`$ and original selector $`i\in[t]`$ use the long prefix by free-word grid in (8). Put $N=rq$. Denote an ordinary length category by $`l\in[r]`$, a free item by $`j\in[q]`$, and a free anchor by $`a\in[p]`$. All four sizes $`t,r,q,p`$ are of order $n$.

In (3)–(4) of [the grid test](grid.md#tying-four-columns-at-once) allow weights $`X_{aj}`$ independently in $`(1/2,3/2)`$. Write $`P_j(s)\in\mathbb R^{p\times q}`$ for the first $s$ units of column $j$ summed together, $`H_j(s)=\langle P_j(s),X\rangle`$. Replace $s$ in the item coefficient by $`\sum_a X_{aj}U_a`$ and the subtracted level $t$ by $`H_j(t)`$, where $t$ here denotes either the item's tag or the fixed reference level. In the ordinary telescoping cost use

```math
 A_l(s)=\sum_j[H_j(s)-H_j(\mu_{lj})]_+
```

for array $`\mu`$. Use $M=2pq+1$ in both penalties. This one quadratic score works exactly as before. Skipped prefixes lose, and the ordinary and reference winners are unchanged throughout the box by positivity. Every coefficient is affine in $X$, including the increments of $`A_l`$. The new individual anchor–item prices are free-bit **pair** prices, beyond the aggregate test of the tractable control.

Implement each test after the previous restrictions by a fixed small positive step over a bounded subbox. For each array choose an open subbox on which the negative winning face is fixed. This is possible by finiteness, with persistent ties allowed. Choose a generic point there as in [the price patch argument](overlap.md#separation-on-one-fixed-translate). Denote its strictly positive factor indices by $`I_{\alpha i\mu}`$. Use every column from the finite list of grid words and representatives in $V$. The rows throughout the subbox are linear combinations of the column functions in $`I_{\alpha i\mu}`$. For an affine family the inverse images of their candidate spans are affine subspaces, and a finite union of proper ones misses some point of the subbox. Thus no derivative of the given factorization is required.

Fix these prices for all arrays. For each array $`\lambda`$ use any of its optimizing trace members for [the four-corner columns](grid.md#tying-four-columns-at-once), denoting their differences at this grid by $`u^\lambda_{lj}`$. Put $`W_{\alpha i}=\mathrm{span}\{u^\lambda_{lj}\}`$ over all arrays and cells on that grid. The column rule is common to all these choices. There is a linear map $`L_{\alpha i\mu}`$ on the slot coordinates into $`\mathbb R^{p\times q}`$ using only coordinates from $`I_{\alpha i\mu}`$ such that

```math
 L_{\alpha i\mu} u^\lambda_{lj}=P_j(\mu_{lj})-P_j(\lambda_{lj}).       \qquad (18)
```

Indeed the four-column slack difference at $`\mu`$ divided by the step equals $`H_j(\mu_{lj})-H_j(\lambda_{lj})`$. Vary each weight separately in the patch, subtract the rows and divide by the displacement and the step. This proves (18). Each used coordinate vanishes individually on all $`u^\mu_{lj}`$ by the four ties. Slots deleted at the outer boundary vanish on all of $`W_{\alpha i}`$. Drop all such slots.

Allow **any** choice of maps (18) using the positive slots, including arbitrary signed multipliers, chosen jointly after all data. In particular discard any partial sum having zero aggregate map on the spaces

```math
 E_{\alpha il}=\mathrm{span}\{u^\lambda_{lj}-u^\nu_{lj}:
                                      j\in[q],\ \lambda,\nu\}.       \qquad (19)
```

This is enough since each partial sum already vanishes on $`u^\mu_{lj}`$. Changes to both polytopes or to the whole nonnegative product are allowed before this test.

## Counting payments after reassignment

Write the chosen map as a sum of fixed coordinate functionals times vector multipliers. Say a slot pays for $`(\alpha,i,\mu,l)`$ when its individual map on $`E_{\alpha il}`$ is nonzero. Define its load by

```math
 \rho_s=\mathbb E_\alpha\sum_{i=1}^t
             \mathbb E_\mu\sum_{l=1}^r
              \mathbf1\{s\text{ pays for }(\alpha,i,\mu,l)\}.          \qquad (20)
```

Use uniform $`\mu`$ on $`[p]^{r\times q}`$ independently of $`\alpha,i`$. These are analysis weights. One slot has load at most $tr$. For each fixed $`(\alpha,i,\mu,l)`$ the rank of (18) on (19) is $`(p-1)q`$, since the differences of prefixes span exactly positions two through $p$ in each column. Each slot has rank at most one. Consequently

```math
 b\max_s\rho_s\ \ge\ \sum_s\rho_s\ \ge\ tr(p-1)q=\Theta(n^4).         \qquad (21)
```

The sum of ranks here measures the required reuse, with multiplicity divided out on the left. In particular even a maximum load $`O(n)`$ would force cubic width. A maximum load $`o(n^2/\log n)`$ would beat counting. These are conditional implications.

Here is a stronger distributional statement. Suppose $`b\le C D\log D`$ for a fixed $C$. Call slots heavy if $`\rho_s\ge n^{2-\epsilon}`$. For a row let $`k_{\alpha i\mu}`$ be the dimension on $`W_{\alpha i}`$ of the coordinate functionals from heavy slots **used with nonzero multiplier** there, counting only slots paying on at least one space (19). For some $`\delta=\delta(C,\epsilon)\gt0`$ and uniformly random $i$,

```math
 \Pr_{\alpha,i,\mu}[k_{\alpha i\mu}\lt\delta D\log D]=o(1).          \qquad (22)
```

This conclusion holds for each simultaneous choice of the maps, using the loads for that choice. A deterministic list of common slots independent of the representation is not assumed.

### Proof

Split the chosen map into the heavy part and the remaining map $`B_{\alpha i\mu}`$. Put

```math
 S_{\alpha i\mu}=\sum_l\dim B_{\alpha i\mu}(E_{\alpha il}) .
```

These are ranks **after** summation, so cancellations are permitted. By (20),

```math
 \mathbb E S_{\alpha i\mu}\le b n^{2-\epsilon}/t
              =O(n^{3-\epsilon}\log n).
```

Outside probability $`O(n^{-\epsilon/2}\log n)`$ we have $`S_{\alpha i\mu}\le N n^{1-\epsilon/2}`$. Fix a grid $`\alpha,i`$. For any subfamily with $`k_{\alpha i\mu}\le k`$ and $`S_{\alpha i\mu}\le S`$, its size is at most

```math
 \left(\sum_{j=0}^{\min(k,b)}\binom bj\right)
                   (1+S/N)^N .                                      \qquad (23)
```

In fact group rows by an index basis of their used heavy coordinates restricted to $`W_{\alpha i}`$. Ignore any slot zero on every (19), which is zero on $`W_{\alpha i}`$ if active. Pick $`\omega`$ in one class. Every basis coordinate kills every member's own four-corner vectors by positivity at the corresponding row. Thus the heavy part at $`\omega`$ kills them all. For arrays $`\lambda,\nu`$ in that class,

```math
 B_{\alpha i\omega}(u^\lambda_{lj}-u^\nu_{lj})
                     =P_j(\nu_{lj})-P_j(\lambda_{lj}).
```

If $`d_{lj}`$ different tags occur in one cell, differences against the shortest one give $`d_{lj}-1`$ independent interval vectors by their last positions. Distinct $j$ use disjoint columns. Hence $`\sum_{l,j}(d_{lj}-1)\le S`$. The class has at most $`\prod_{l,j}d_{lj}\le(1+S/N)^N`$ members. This proves (23). This argument transfers [the signed splitting estimate](../common-corrections/split.md#2-split-the-signed-price-readings) at `027f53c5f155e4444072032acf9da07f05779ed7` to actual mixed differences of translated columns in each of the residual grids. There is no orientation factor for a labeled inequality.

Take $`S=N n^{1-\epsilon/2}`$ and $`k=\lfloor\delta D\log D\rfloor`$. The log of the second factor is at most $`(1-\epsilon/2)N\log n+O(N)`$. By bounding $b$ above by $`\lceil C D\log D\rceil`$ the first log is at most $`(\epsilon/4)N\log n`$ for sufficiently small fixed $`\delta`$, by the binomial estimate. The full array count has log $`N\log n-O(N)`$. Dividing proves an exponentially small fraction on each grid at this $S$, in addition to the exceptional probability already estimated. This gives (22).

In particular even if one discards the directions visible in the original display, rank in (22) drops by at most $D$ on restriction to the projection kernel. At counting cost, $`\Omega(D\log D)`$ physical slots are each used on a constant fraction of the rows in this distribution and have load at least $`n^{2-\epsilon}`$. Indeed the active rank is at most the number used, and no slot is used on more than all rows. The statement holds also for a distribution concentrated on a single trace, recalculating (20). The heavy labels may differ between distributions.

### Cost interpretation

For an exact signed affine and binary maximum graph, the [nonnegative split](../../reports/2026-12-30-100827-visible-chains.md#6-which-signed-comparisons-must-switch) gives a positive lift with two slots per physical maximum. This uses the two lower epigraph inequalities of each monotone node and LP duality, as in [Hertrich and Loho, v4, Propositions 3.3 and 4.2](https://arxiv.org/pdf/2411.03006v4#page=12). One can use the global split here. For uniform absolute error on all real prices first pass to the homogeneous limit along rays. Apply (18)–(23) to that specific lift. For $G$ gates use $b=2G$. The number of distinct gates among the used slots is at least half the slot count. For a gate count its occurrence at a tuple once if either slot pays. Its load is at least each of its slot loads and at most their sum. Thus $2G$ times the maximum gate load suffices on the left of (21). No lower bound on the signed adjoint of a particular implementation follows, and no gate is replicated for different traces.

The obstacle left by (22) is precise. A counting-width representation must have a large span of active measurements on the **same** mixed differences despite discarding the low-load terms. Proving that some redesign or reassignment keeps this dimension small on a positive fraction of the tests would exclude that budget. Neither (22) nor mere visibility of the projected coordinates gives such an upper bound. The [two-count control](control.md) lacks the payload–free products even before the prices $X$ are varied.
