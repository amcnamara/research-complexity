# One interior edge saves one doubling

RED · Counterexample and sharp boundary for the [terminal exchange test](../shared-ports/exchange.md) at `ff51d4db3c5ec6e614d63a5e68f4faf6e089889b` · Author proof · [Checks](flags.py)

## A fixed flag table

On $r$ independent triples let $F$ be zero on constant triples and $-1$ on mixed triples, summed over blocks. This is the published signed score, maximizing $`-3x+\sum_j(2xy_j-y_j)`$ over one bit per triple. The flags $`y_j`$ can be fixed by the independent exits in the [face control](result.md). Product to XOR substitution makes the contribution minus the number of disagreements. No approximate maximization over flags is assumed here. The claim concerns the whole table, with the price data given before the flags.

Take the pointwise maximum over $L$ alternatives. Each is a weighted matching table in a finite loopless multigraph with arbitrary sharing, fixed vertices required covered or uncovered and other vertices free. Add any affine score on the flags. Read each flag, up to complementation, by saturation of a distinct vertex, **except for at most $k$ flags** that may be arbitrary affine functions of edge incidences in $[0,1]$ on every feasible matching before any flag restrictions. Read the table at a binary word by requiring exact equality of all readings. Infeasibility gives $`-\infty`$. Graphs, prices, exceptional positions and all maps may differ between alternatives. This includes one chosen edge per exception.

For $`0\le k\le r`$, with exact values or uniform absolute error strictly below $1/2$, the minimum is

```math
L=2^{r-k}.
```

**Lower bound.** Assign every constant-on-triples word to one winning graph and matching, breaking ties arbitrarily. Two such words assigned to the same graph with the same exceptional readings must coincide. Otherwise start an alternating path at a changed terminal in their symmetric difference. The path ends at another changed saturation, possibly at a free auxiliary. Switching this path between the matchings preserves the sum of edge scores and respects fixed requirements. Each exceptional reading has unchanged sum across the pair by affinity. Since the old pair agreed at an endpoint zero or one, boundedness forces both new values to equal that endpoint as well. Thus both switched matchings still give binary words and their combined affine flag score is unchanged. At most two terminal flags change in each. At least one triple is split in both words. Their two scores therefore sum to at most $`-2+2\epsilon`$, contradicting the starting lower bound $`-2\epsilon`$ at error $`\epsilon\lt1/2`$. Every graph receives at most $`2^k`$ words. This proof still works when the upper and lower errors sum to less than one.

**Upper bound.** For each of the $k$ replaced triples use the following simple bipartite graph. The two terminal saturations are $u,v$ and the indicator of the middle edge $BC$ is $w$. All other vertices are free. The path $u,A,B,C,D,v$ has edge weights $1,2,2,2,1$ in order. Add $AD$ of weight one and $uv$ of weight $-1$, then subtract four. The unshifted maxima at $(u,v)=00,10,01,11$ are $(4,3,3,3)$ when $w=0$ and $(3,3,3,4)$ when $w=1$. Switching the whole path from $000$ to $111$ changes both endpoint flags **and** the interior flag. For each remaining triple fix a center bit and charge minus its disagreement count by affine terms on three private terminal edges. Take the disjoint union and list all $`2^{r-k}`$ center choices. This is exact, including ties.

## All signs on the independent triple

The escape works for every table $`g(y)=\ell(y)+\max(0,c+\sum_j a_j y_j)`$, with signed coefficients and affine $`\ell`$. Orient each variable with negative $`a_j`$ by complementation before reading the flags. In these coordinates every mixed second difference is nonnegative. Indeed the increment of the positive part under a nonnegative step is nondecreasing in the base argument. This is the only property used below.

**Five vertices suffice.** Complement one of the first two oriented flags and call it $v$, calling the uncomplemented one $u$. Leave $w$ as the edge flag. Write $f$ for the reindexed table. At each $w$ subtract $f(0,0,w)$ to get the four entries $`(0,U_w,V_w,W_w)`$ in order $00,10,01,11$. Choose which flag to complement so $`W_0\ge W_1`$. Interchanging the choice negates both $W$ values. The second differences give

```math
U_1\ge U_0,\quad V_1\le V_0,\quad W_i\le U_i+V_i,\quad H=U_1+V_0-W_0\ge0.
```

On terminals $u,v$ and auxiliaries $A,B,C$ use the following weights. Read $w$ on $BC$.

| Edge | $uA$ | $vA$ | $uv$ | $uB$ | $vB$ | $AC$ | $BC$ |
|---|---|---|---|---|---|---|---|
| Weight | $`U_1`$ | $`V_1`$ | $`W_1`$ | $`U_0`$ | $`V_0`$ | $H$ | $0$ |

When $w=1$ the remaining triangle gives precisely the four normalized values. With $w=0$ the four are

```math
H,\quad \max(U_1,H+U_0),\quad \max(V_1,H+V_0), \quad\max(H+W_1,U_1+V_0,U_0+V_1).
```

These equal $H$ plus the normalized entries at zero. Add the affine offset $f(0,0,w)-(1-w)H$. A finite table on all eight flags needs at least five vertices under this one-edge convention. The observed edge must avoid both terminals. With that edge present a lone saturated terminal needs a fifth vertex. With only five vertices each lone terminal needs the same spare neighbor and the two simultaneously need their direct edge. This triangle proves six are necessary in a bipartite graph.

**Six also suffice for every such table in a bipartite graph.** Return to the first orientation of $g$ with all second differences nonnegative. Write $b,p,q,z$ for its constant and unary coefficients in the multilinear expansion on $(u,v,w)$. Write $P,Q$ for the $uw,vw$ coefficients. Let $j,h$ be the $uv$ differences at $w=0,1$. Put $c'=h+P$, $d'=h+Q$. In the six-vertex graph above replace the path prices by $(0,c',0,d',0)$ and the two chords $AD,uv$ by $h,j-c'-d'$ respectively. The four values before affine correction are

```math
(c'+d',d',c',j)\quad(w=0),\qquad (h,0,0,0)\quad(w=1).
```

Indeed $`c'+d'\ge h`$, $`j\ge0`$ and $`j+h\le c'+d'`$ by nonnegativity of the other two conditional mixed differences. Add

```math
b-c'-d'+(p+c')u+(q+d')v+(z+c'+d'-h)w.
```

This matches $g$ at all vertices. All choices precede the flag word. In either realization, after reading the flags the discarded bit is recovered by the sign of $`c+\sum_j a_jy_j`$ in original coordinates, retaining both values at zero. Only flag values and these decoded choices are claimed. Internal matching multiplicities can differ. This represents the independent table as a counterexample to the proposed transfer. It does not attach an interior edge to an outside row as a terminal.

Each single alternative above uses at most $6r$ vertices and $7r$ edges. With $b'$-bit integral inputs, forming the eight entries and choosing orientations take a constant number of additions and comparisons per block. The weights use $b'+O(1)$ bits, the total offset $`b'+O(\log(r+1))`$. Sparse printing costs $`O(r(b'+\log(r+1)))`$ bits per alternative. Explicitly listing the alternatives multiplies this by $L$.

## Two tests of the missing premise

**Any positive overshoot.** Keep exact binary fibers but allow one affine reading in $`[-2^{-b},1+2^{-b}]`$ for an integer $`b\ge1`$. One graph now suffices for the whole $n=3r$ flag test. Use one mandatory star center per triple, with eight leaves carrying the eight table entries. Call the chosen words $z$. Each $`z_i`$ is a sum of designated edge indicators. Separately take $n-1$ private terminal edges with saturations $`q_i`$. Read those as the first flags and use as last flag

```math
z_n+2^{-(n+b)}\sum_{i=1}^{n-1}2^{i-1}(q_i-z_i).
```

The perturbation has magnitude below $`2^{-b}`$. It vanishes exactly at agreement by uniqueness of binary expansion. Thus any binary fiber reproduces exactly the intended word, score and ties. An explicit map takes $`O(n(n+b+\log(n+1)))`$ bits. The same test would be invalid as a hull projection. Matchings away from the queried fibers can now report values outside the binary interval. Such overshoot cannot occur on a true lift of the original bounded coordinates.

**Common summand.** Add independent unit segments along all flag axes, with zero fixed score. For a flag price $p$ this adds $`\sum_i\max(0,p_i)`$, using $2n$ inequalities on each copy, and retains every tied original response on synchronized subtraction. If the original flags are still read separately, their fixed-flag table just gains a common constant for fixed segment prices. If the summed flags alone are observed, every binary word now has value zero by taking all original flags zero. At doubled corners $2y$ the old $F(y)$ is forced again, even in the convex hull. Thus a test at the old binary observations can disappear under the same cheap addition. Requiring the old terminal interpretation after this change needs justification.

## Optimized prices and arbitrary common addition

There is a related precise count after optimizing the flags. In the [price model](../shared-ports/prices.md) at `bfeaf4c5b885cbd1e8a84aa80198a72831d23787` use its **disjoint** slice. Permit only one price coordinate per vertex vector, together with up to $k$ edges per graph having arbitrary additional linear prices. For any compact convex common summand the price result implies $`L\ge 2^{r-k}`$, also under its finite grid and $1/8$ error assumptions. Condition each alternative on the subset of exceptional edges present. Delete all other exceptional edges. Fix each chosen edge, putting its full affine contribution and those of its ends in the offset, then remove its ends. Discard impossible branches. This yields at most $`2^k`$ alternatives with only one-coordinate vertex prices, so the published lower bound applies. More precisely the sum of the numbers of feasible exceptional patterns must be at least $`2^r`$.

At zero summand the six-vertex example attains this. Supply the first two probes as terminal prices and the third on the observed edge, scaling just the fixed contributions by the test scale. On the other triples use the same center list with arbitrary unary probe prices. Taking the maximum over matchings now also maximizes over flags. The equality of tables preserves all maximizing flag words, including ties. Adding a common box along individual price axes still attains the bound by disjoint optional edges priced at one endpoint each. Attainment for every convex addition is not asserted.

The two-port control uses no exceptional observations. Four values require just the terminal pair and one common neighbor, assigning the three differences from the empty value to the corresponding edges. Replacing products by XOR with singles present leaves these same table comparisons after score pullback. Arbitrary dense vertex mixing is a different charge, addressed by [the dimension test](dimension.md). Neither argument constrains unrestricted affine lifts.

## Comparison and checks

[Kazda, Kolmogorov and Rolínek, Lemma 59](https://arxiv.org/pdf/1602.03124v6#page=29) pair changing terminals by alternating paths. [Shao and Živný, Definition A.1 and Lemma A.2](https://arxiv.org/pdf/2301.11761v4#page=33) concern terminal realizability. The [published comparison](../shared-ports/slices.md) already notes the eight-leaf escape with unrestricted affine observations. The restricted changes here are one exceptional coordinate per saved doubling, a single edge on a minimum-order graph for the local signed table, and the endpoint range condition. The optimized lower estimate is conditional on the cited price result. The fixed-flag proof does not need that estimate.

Run `python3 -B flags.py` here. The test enumerates all matchings on both seven-edge graphs for 6,561 signed coefficient tables with 5,052 tied bit entries. It checks every word and replacement count through three triples for $F$ and 2,080 small overshoot examples. The general claims have hand proofs, with no independent review or priority claim.
