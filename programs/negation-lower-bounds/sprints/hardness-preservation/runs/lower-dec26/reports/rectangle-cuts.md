# How many native edges do planted rectangles cost?

**Supervisor candidate for [native](../../../../../OBLIGATIONS.md) and [global](../../../../../OBLIGATIONS.md).** A forward link made from the [balanced matching pair](https://github.com/amcnamara/research-complexity/blob/7a10f41fe5395445778e37428208c21af20bb27b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md) pays quadratically in the side of the planted rectangle when every native edge is an OR of boundedly many conjunctions. The conjunctions can be arbitrarily long. Even slowly growing numbers of alternatives force a superlogarithmic cost per link at polynomial test prices. This rules out reaching the mixed construction's length by a class of transfers. It leaves unrestricted single-orbit lists open.

## Two simultaneous distributions

Use native HALF-CLIQUE at $v$ vertices with $`N=\binom v2`$ edge coordinates and threshold $`\lceil v/2\rceil`$. A positive test is a nonuniform binary AND and OR DAG. Each gate costs one, with free constants, wires, fan-out, arbitrary depth, reuse and redesign. For the source take an $`r\times r`$ board with $`r=2h-1`$. A plant is exactly an $`h\times h`$ rectangle of ones. A negative board has every entry except a permutation matrix. Let

```math
B=\binom rh,\qquad D=120T2^T,\qquad
T\ge1,\quad r\ge1024 T^2 2^T,\quad B\ge4NT.
```

Here $h,T$ are integers. Fix one common map to graphs, correct on **every** plant and every negative board. Each edge function is representable by a disjunction of at most $T$ conjunctions of raw entries. Include constants and allow arbitrary overlap, shared gates, repetitions and arbitrary reuse of cells. This is a condition on the functions. The bound holds even without charging for the map. A direct binary realization uses at most $`NT(r^2+1)`$ gates after removing repetitions. Any test pulled back through it must account for that price or the actual shared size.

Let $Y$ be the mean number of edges under a uniform plant and $Z$ under a uniform negative board. Then

```math
 Z-Y\ge \frac{h^2}{2D}. \qquad (1)
```

Thinning positive images and enlarging negative images while retaining the signs can only increase the difference. In particular if each planted image contains a representative of a specified yes orbit, and every negative image is contained in a representative of a specified no orbit, (1) holds for their **fixed** edge counts. The actual hard source laws in that case need not be uniform. The uniform averages only test the map.

## One selected term per active edge

Fix a plant. Choose any one passing term per present edge. Their supports cover every one of its $`h^2`$ cells. Indeed for a missed cell there is a permutation meeting the rectangle just there. Use that cell, match the other $`h-1`$ planted rows bijectively to the outside columns and match the outside rows to the remaining planted columns. Every selected term still passes on the complement. The resulting no graph contains the entire yes graph, contradicting monotonicity. This step is independent of which clique is present.

Simplify constant functions first. A term using more than $h$ rows or more than $h$ columns never passes on a plant. Remove all such terms and also those using exactly $h$ rows or exactly $h$ columns. Any latter term passes with probability at most $`1/B`$. Thus with probability at least $`1-\alpha`$, where $`\alpha=NT/B\le1/4`$, no removed term passes anywhere on the plant.

On every plant choose one passing remaining term per still active edge. Write $`C_i`$ for the expected number of distinct cells in the term chosen for edge $i$, counting zero for an inactive or constant edge. On a plant avoiding all removed terms these are valid original certificates, so

```math
\sum_i C_i\ge(1-\alpha)h^2. \qquad (2)
```

## From selected cells to a difference of means

For a remaining nonempty term meeting $a$ rows and $b$ columns, put $`m=\max(a,b)`$. Its plant probability $p$ is the probability of containing all these rows and columns. Its negative probability $q$ is at least the probability of avoiding the entire bounding box with a uniform permutation. By transposing take $`a=m\ge b`$. Then

```math
p=\frac{\binom ha\binom hb}{\binom ra\binom rb}\le(2/3)^m,\qquad
\frac qp\ge \frac{\binom ra}{\binom ha}\frac{\binom{r-a}b}{\binom hb}
\ge (3/2)^m . \qquad (3)
```

Indeed the images in the inverse permutation of the $b$ columns must miss the $a$ rows to avoid that box. Here $`a\le h-1`$ ensures $`r-a\ge h`$. The estimate can fail at the boundary. With $`h=2`$ a full two-by-one box has $`q/p=3/2`$, below $`(3/2)^2`$.

Let $`P_i,Q_i`$ be the two probabilities for the **whole** remaining disjunction on edge $i$. We claim $`Q_i-P_i\ge C_i/D`$. Constants are immediate.

* If every remaining term has $`m\ge16T`$, then $`(3/2)^m\ge T(1+m^2)`$. At $`m=16`$ it exceeds $`m(1+m^2)/16`$, and the latter grows at a ratio at most $`(17/16)^3\lt3/2`$. Use (3), the maximum dominating the sum divided by $T$, and the union bound. This gives $`Q_i\ge\sum (1+m^2)p\ge P_i+C_i`$ over those terms.
* Otherwise one term uses fewer than $`(16T)^2`$ cells. It passes on the negative board except with probability at most $`(16T)^2/r\le 2^{-T-2}`$. On the plant, exclude one specified row from each term. At most $T$ distinct exclusions suffice, so the probability that **all** terms fail is at least

```math
\frac{\binom{h-1}T}{\binom rT}
=2^{-T}\prod_{i=0}^{T-1}\left(1-\frac{1+i}{r-i}\right)
\ge 2^{-T-1}.
```

The sum of subtracted fractions is at most $`T^2/(r-T+1)\le1/2`$. Hence $`Q_i-P_i\ge 2^{-T-2}`$. Also $`C_i\le\sum m^2 p\le30T`$ because $`\sum_{m\ge1}m^2(2/3)^m=30`$. This proves the claim including the small-term case.

Restoring the removed terms increases the expected yes count by at most $`NT/B`$ by a sum over terms. It cannot decrease the no count. Thus $`Z-Y\ge(1-\alpha)h^2/D-\alpha`$, which implies (1) since $`h^2\ge D`$.

## What follows for alternating lists

Suppose an [alternating list](https://github.com/amcnamara/research-complexity/blob/7a10f41fe5395445778e37428208c21af20bb27b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-orbits/growth.md) of native laws has directed drop at most $`\delta`$ for every positive test of price $`2N^2`$ on every link. The same intermediate law serves both incident links. Say a forward link uses the map above either with the two uniform source laws, allowing sign-preserving thinning, enlargement and relabelling, or with the two orbit containments. Mixtures with a common index law on both signs also qualify component by component, with the same lower bound if it holds uniformly. Other links can have arbitrary laws.

Let $K$ count forward links. Every link can lose at most $`N\delta`$ in mean edge count, by the individual wire tests. Thus the sum of (1) over qualifying links is at most $`N+(2K-1)N\delta`$. For single orbits and $`\delta\lt1`$ the budget is just $N$, since all edge-count thresholds are positive at the stated price by prefix counting.

**When source hardness supplies the scale.** Suppose $`T\le h`$ and the two source promises admit laws with directed gap strictly below one at positive price $`2N^2`$. Then $`B\ge4NT`$ for all large $N$. Otherwise $`2^{h-1}\le B\lt4Nh`$ forces $`h=O(\log N)`$. For each of the $B$ row choices take the AND down those rows in each column, then test for at least $h$ such columns. The OR over row choices costs $`O(Bh^2)=o(N^2)`$, accepts every plant and rejects every negative board since exactly $`h-1`$ columns avoid its missing entries on those rows. This contradicts the gap. Hence $`h=\Omega(\log N)`$ by $`B\le4^h`$.

For bounded $T$ there can therefore be only $`O(N/\log^2 N)`$ qualifying links in a single-orbit list, or in any list with $`K\delta=O(1)`$. Even at $`1\le T\le(1-\eta)\log_2 h`$ for fixed $`0\lt\eta\lt1`$, the side condition on $r$ holds eventually and (1) is $`\Omega_\eta(h^{1+\eta}/\log h)`$. This permits only $`o(N/\log N)`$ such links under the same conditions. In particular it cannot account for a whole list at the [mixed construction's fixed-price scale](https://github.com/amcnamara/research-complexity/blob/7a10f41fe5395445778e37428208c21af20bb27b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md). The [clique-versus-colouring argument](https://github.com/amcnamara/research-complexity/blob/7a10f41fe5395445778e37428208c21af20bb27b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-orbits/growth.md) uses a different source and direct wires. The present comparison uses the balanced rectangle and permutation complements. Neither covers arbitrary positive edge functions.

**Why the exceptional term matters.** Take $`v=2B^2`$ and put in a fixed clique on $`v/2-1`$ vertices. Assign each of the $`B^2`$ plants a distinct outside vertex. Only its spokes into the fixed clique are enabled by the conjunction of all cells of that plant. Leave all other edges absent. A plant makes exactly one such vertex complete the clique. A negative board enables none. These are single orbits and $`Z\lt Y`$ even with $`T=1`$. This example violates the size condition on $B$ and supplies no small-gap link.

**Verification.** [Finite controls](rectangle_cuts.py) check 1,335 plants and 20,537 single-cell intersections through side parameter four, 177,619 permutation and row-set exclusions, 35,990 remaining shapes through parameter sixty, 4,160 large-term inequalities and five exceptional sizes. [Lean with Std](RectangleCuts.lean) checks the abstract coverage implication and the final scaled inequality at trust zero with warnings fatal. The distributions, gate accounting and asymptotic steps are by hand. No independent review or priority claim.
