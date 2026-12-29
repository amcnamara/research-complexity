# Counts of local tests lose only constantly many levels

**SPREAD · reuse · candidate.** Take $m$ monotone Boolean tests on the ports. Give test $i$ a support $S_i$ of host **vertices**, so that the ports there suffice to determine its value. Sets may overlap and the physical tests may share arbitrary gates. The supports are semantic. No separate gate price per test is assumed. Use any monotone side observation $A$ determined by the test count and, optionally, exact rank $R$. Then

```math
 \sum_i |S_i|=O(P),\qquad \max_i |S_i|=o(P)
 \quad\Longrightarrow\quad F(A)\ge F_0-O(1). \qquad (1)
```

In particular (1) covers $`m=O(P/\ell)`$ arbitrary tests on $`O(\ell)`$ vertices each for $`\ell=\log_2 P`$. Their count can have positive chain height $`\Theta(P/\ell)`$. Even allowing $A$ to depend on **all the labelled test bits** and $R$ gives $`F(A)\ge F_0-O(m+1)`$ under the two support bounds. A denser version of (1) for counts, for each fixed $`\epsilon\gt0`$, is

```math
 \sum_i |S_i|^2\le P^{2-\epsilon}
 \quad\Longrightarrow\quad F(A)\ge F_0-O(\ell^2). \qquad (2)
```

These are simultaneous bounds on the observations, including when they are outputs of one common positive circuit. They use expansion of the fixed graph. No monotone circuit hardness hypothesis enters. The missing premise for an unrestricted scalar is the representation by such tests.

## Fixed comparison

Keep the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The labelled Lift2 ordered split graph on $v$ vertices, socket and link trees, request order, constants, matching and first-core singleton charge are fixed before any circuit. The $P=16v$ inputs enable local binary edge-address tuples at four-regular vertices. A positive contains a coherent choice of one tuple per vertex. A negative is contained in the enabled tuples of common binary two-entry edge tables whose selected entries sum to the given local charge modulo two. Both closures require zero error and all gap answers are free. Charge each physical binary AND, OR and unary NOT once, including input complements and shared producers. Inputs, constants, wires, fan-out and depth are free in these nonuniform circuits.

Use the [fixed grid](../l3-grid-order/rows.md#fixed-inputs-and-count) at `37d531a4b0f389045b688b7e6fd998960110dee1` with the [reviewed seven-rank selector](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197`. Each 64-cycle group has bounded order. List the boundary strings admitting an internal completion through enabled tuples. The sum of the binary affine dimensions of these lists, empty contributing zero, is $R$. There are $`D=\Theta(P)`$ crossing incidences. The NOT-input word is $`p=\lfloor R/7\rfloor`$. On attained cells $`(p,A)`$ mark all occurring signs, then order coordinatewise. On an increasing chain charge one between consecutive cells if $p$ strictly increases from a cell supporting a positive to one supporting a negative. Let $F$ be one plus the maximum charge ending at a cell supporting a negative. The baseline is

```math
 F_0=\left\lceil (D-1)/7\right\rceil .
```

Indeed negatives have rank at most $D-2$ and every rank through $D-2$ carries both signs, by the cited argument. If $L$ different integer ranks have paired signs with equal $A$ at each and **nested** positive representatives in increasing rank order, then $7F\ge L$. Take one cell per distinct value of $p$.

This applies to arbitrary final decoders seeing the supplied codes. Expanding a cell by its sign $s$ gives $`(2p+s,A)`$. As in [the decoder calculation](../l3-grid-order/scalar.md#pay-for-the-supplied-code) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736`, the least number of decoder NOTs with unlimited binary gates is $`\lceil\log_2 F\rceil`$. The count does not constrain a redesign with access to the underlying ports.

## Placing short paths

Include the old rank groups among the forbidden endpoint sets. They contribute $v$ to the sum of sizes and $O(v)$ to the sum of squares. For a uniform stationary lazy walk on the fixed graph, write $`\rho\lt1`$ for a uniform bound on the norm of the transition matrix on the mean-zero subspace. Such a constant follows from the given fixed expansion and [Hoory, Linial and Wigderson, Theorem 2.4](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/HLW06/hlw06.pdf#page=16), since laziness removes negative eigenvalues. After $r$ steps, the probability that both ends are in any one set $S$ is at most

```math
 (|S|/v)^2+\rho^r |S|/v .
```

Subtract the mean from its indicator and bound the inner product with its $r$-step image. Under (1), summing the first terms gives $o(1)$. Taking $r$ a large constant makes the sum of second terms less than $1/8$. Also require both endpoints to occur in at most $K$ test supports, for a sufficiently large fixed $K$. The expected number at a uniform vertex is bounded, so the additional failure probability is below $1/4$. Thus a fixed positive fraction of walks qualify.

There are $`\Omega(P)`$ vertex-disjoint qualifying paths of length at most $r$. After selecting a small linear number the probability of meeting a used vertex is at most $`(r+1)`$ times the used fraction by stationarity. Avoid them and erase loops. The endpoints lie in different rank groups and no test reads both endpoints of one path. For any **fixed** number of paths one may also insist that no test reads endpoints of two selected paths. Exclude from the next two endpoint choices every support meeting the earlier endpoints. At most a fixed number of sets of size $o(P)$ are excluded.

Under (2), take $`r=O(\ell)`$ large enough that $`\rho^r\le P^{-3}`$. Take $`k=\lceil 10\ell\rceil`$ independent walks. With probability tending to one no endpoints within any walk or across any two walks belong to a common forbidden set. Indeed the within-walk sum is $`O(P^{-\epsilon}+P^{-1})`$ per walk and between independent walks the first terms alone suffice per endpoint pair. Different walks meet with probability at most $`(r+1)^2/v`$ per pair. Union bounds and loop erasure give the required paths. Drop constant tests and use $K=P^2$ as a loose occurrence bound.

## One common rank interval

Use $k$ vertex-disjoint paths from the placement. On internal path vertices allow precisely the two tuples propagating a common path bit with every nonpath bit zero. At each endpoint fix the path bit to zero or one, all others zero. A top endpoint will mean allowing both. In every rank group touched by the paths, let all other vertices allow only their all-zero tuple. The total crossing incidence count $E$ of these groups is $`O(k(r+1))`$.

* Matched endpoint bits on each path give a coherent positive, with all other edges zero.
* A mismatch gives a negative. Use slope one exactly on the mismatched path and offsets along any path from the physical charge to its endpoint pinned one. In other words the entries are the offset and the offset plus slope. Internal path vertex tests require equal bits, the endpoints require the two stated bits, and all other vertices pass. Other mismatches do not matter.
* The local affine dimensions at **fixed** endpoints are independent of the values fixed there. Within a rank group each internal portion of a path meets at most one original endpoint since the endpoints are in different groups. A segment therefore carries a free bit or a prescribed bit, independently across segments. All off-path bits are zero. Changing a prescribed bit translates the boundary set. A path can reenter a group. Its different portions are not identified across a crossing when computing the local rank.

In the untouched groups keep all internal addresses free and pin every crossing incidence to zero. Free these incidences one by one in fixed order. This gives $`T+1=D-E+1`$ padding choices $`q=0,\ldots,T`$ contributing exactly $q$ to the rank. The exterior always admits zero, also on an edge crossing to a touched group. With path states fixed, the input only increases with $q$.

## The same positive choice works for every padding

Orient each path and let $x$ be the $k$ first endpoint bits. For counts insist that each test reads at most one endpoint in the entire collection. Set the second endpoint bits later. Consider only the tests touching first endpoints, at most $kK$ of them. Each such test has a pair of Boolean responses for the two assignments to its one endpoint, independent of every other endpoint. Each response is monotone in $q$, so all these tables together have at most $`1+2kK`$ successive regimes in the sweep.

At one regime, the sum of these touching tests as a function of $x$ takes at most $`1+kK`$ values. At most that many choices of $x$ are alone in their fibers. Choose $k$ such that

```math
 (1+2kK)(1+kK)\lt 2^k. \qquad (3)
```

A fixed sufficiently large $k$ works under (1). The stated logarithmic choice works under (2). By a union bound there is a **single** $x$ such that in every regime some different $y$ gives the same sum. Use $x$ at both ends of the positive and $y$ at just the first endpoints of the negative. All tests outside the sum see the same inputs on both. The count and rank agree at each padding, and the positive is nested throughout. Thus $`7F\ge D-E+1`$, proving both claims.

For a joint additive summary replace $1+kK$ in (3) by the number of possible partial summaries from the touching tests. This also works for commutative monoid aggregation where the contribution of the untouched tests combines with that summary. If the partial range is polynomial, $`k=O(\ell)`$ suffices under (2), increasing the constant to reflect the degree. The conclusion charges no free arithmetic gates. It is a lower bound even if the aggregation were available.

## Arbitrary postprocessing of the flags

Under (1) use only the within-path exclusion. Take $k=m+1$ paths, possible for $m=o(P)$. For larger $m$ outside the small linear packing guarantee the claimed $O(m+1)$ error is automatic with a larger constant. The following procedure loses no padding values. It uses a joint observation before postprocessing, without pricing individual thresholds independently.

Start with all endpoints at top, $u=T+1$ remaining padding values, and the full flag vector at padding $u-1$ denoted by $a$. Use a fresh path. Find the longest final interval of the remaining paddings $`0,\ldots,u-1`$ where **both** matches $00,11$ on the path give $a$, with everything else fixed except the padding. Its length $l$ may be zero. If $l\lt u$ choose the match which changes the vector at padding $u-l-1$, breaking ties arbitrarily. Otherwise choose either match.

On the successful interval use that chosen match for the positive. Flip its first endpoint for the negative. Each flag reads at most one of the two endpoints and therefore agrees with some match. Hence both vectors are $a$. Ranks agree by translation. If $l=u$ stop. Otherwise freeze the chosen match, set $u$ to $u-l$ and continue with a fresh path. The next top vector is strictly below $a$, since fixing endpoints only deletes tuples and padding decreased or stayed fixed. At most $m$ strict changes are possible. Empty successes also pay a change.

All padding values are covered. The positives remain nested because the earlier choice is frozen, and the rank on touched groups cannot increase during the descent. Thus ranks strictly decrease across successful intervals as well as inside them. Reversing gives $`7F\ge D-E+1`$, as before. Here $`E=O(m+1)`$. The proof allows any monotone result determined by the flags and exact rank. Monotonicity of the postprocessing rule away from attainable tuples is unnecessary.

## Limits and tests

The [two original cuts](../l3-grid-order/rows.md#two-cuts-of-the-observation) compare rows against all completions. Here the path endpoints change the cut and only a nested exterior sweep has to be protected. The [earlier interval method](../l3-grid-order/height.md) at `934dd225d1e0fa548b0d57d28b1e67cc22f5c192` pays a hard block per change. The crossed matches replace that block for the indicated local class. The [concurrent long paths](../l3-shared-columns/paths.md) at `ed3c70a5f11bd4b7c567d74d11e2e8179a16e9fc` also propagate equality. Their additional checks and placement goal are different. No priority claim follows.

[Paths.lean](Paths.lean) checks the simultaneous collision inequality, the single-path cross and the strict rank comparison given the interval bounds. [The replay](paths.py) uses 12 paths on the square of a 96-cycle, recomputing affine ranks on adjacent pairs, coherent tuples and covering columns at each padding. For 41 systems it checks 2,993 paired ranks in each of the count and vector tests, 1,417 table regimes and 473 vector stages including a run using all 12 paths. It does not test expansion. The placement, circuit interpretation and asymptotic claims are by hand.
