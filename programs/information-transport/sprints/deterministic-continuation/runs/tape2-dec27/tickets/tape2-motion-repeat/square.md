# A conditional transfer for sparse crossed answers

**MOTION · scope of the earlier steering.** The initial condition was a diagonal with few compatible crosses. Here is the general scan test, including its exact loss for that condition. The stronger [repeated movement proof](price.md) uses additional structure from crossed.md. A sparse diagonal by itself supplies neither intact cores nor disjoint copies.

## One common interval under a prefix cap

Fix before the machine $M$ indexed pairs $`(p_i,s_i)`$ of equal-length prefixes and equal-length suffixes, with all $`p_i s_i`$ YES. Draw the index uniformly. Connect two different indices if **either** crossed input is YES. Let $E$ be the number of these undirected edges. Keep the sprint deterministic full-domain model, no feedback and one verdict. This lemma also allows a common initial work configuration depending on length. Use finite state and alphabet sizes $Q$ and $`g\ge 2`$ including the stationary draining convention.

Take an integer prefix move cap $P$, $`W=2P+1`$, positive integer scan and change targets $`w,d`$, and group size $`K\ge2`$. Put

```math
H=2QW^5\left(g^w+\sum_{j=0}^{\min(W,d)}\binom Wj(g-1)^j\right).
```

Among rows using at most $P$ moves to reach the cut, all except at most

```math
\sqrt{(K-1)H(M+2E)}
```

can be grouped into sets of $K$ indices. At $`E=0`$ the exception count is at most $`(K-1)H`$. Divide by $M$ for mass under the original law. Above-cap histories already pay more than $P$ **before** the cut.

Every group has just the diagonal YES labels. Every one of its $`K^2`$ runs subsequently scans the same interval of at least $w$ absolute old work sites, including at least $d$ sites changed from initialization and still carrying identical altered symbols at the cut. Each pays at least $`w-1`$ distinct old edges on that run. No assertion requires the machine to retain an old symbol after its first new scan. The prefix charge on each run is its own earlier movement. There is no addition over different columns.

### Record and grouping

On a diagonal run watch the interval of old sites scanned after the cut, stopping at the first scan jointly attaining the two targets, before the update. Otherwise observe to halt. The interval contains the cut head and is the intersection of the old span with the ongoing scan interval. At a hit its length is exactly $w$ or its number of changed cut symbols is exactly $d$, since at most one new site is added. At a miss at least one count is smaller.

Give the cut state, head, old span endpoints, scanned old endpoints, stop flag, and the **cut** symbols of that interval. Measure positions from the common initial head. There are at most $H$ records. The short word term uses the recorded endpoints to determine length. The sparse term uses the common initial symbols at the absolute addresses.

Run any member's column from any other member of its record class. Through the observed part, sites read within the old span have identical initial values for the continuation, and sites outside are unchanged from the common initialization. The same local transitions, updates, input pauses and marker steps therefore occur. A miss would accept a crossed word in every such replay. Within an independent subset of size $K$ that is impossible. Every pair in the subset has both crosses NO. Hence every such square really pays the stated price.

Greedily take independent sets of size $K$ within record classes until none remain. In a remainder of size $x$ with $y$ edges a random ordering selects an independent set by keeping each vertex earlier than all its neighbors. Expected size is the sum of reciprocal closed degrees, at least $`x^2/(x+2y)`$ for $`x>0`$ by Cauchy. Thus $`x^2\le(K-1)(x+2y)`$. Sum over classes and apply Cauchy again to obtain the bound. Edgeless remainders have size at most $`K-1`$ directly.

## Two laws at the same published revision

Use SOURCE at `c84c83f65b2f928ee26f1b5ff192483c34b193fa`. Only the first law is used in [the quadratic bound](price.md).

* For [crossed.md](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md), the whole matching matrix at I is an identity. Fix $A$ and use $`b=m`$ free payload bits. At II the same identity holds for matching halves. For any cut with only $`b\le m`$ literal final bits remaining, fix $A$ and a stem of $`m-b`$ payload bits. The remaining payload bits are exactly those final bits. Uniqueness against all alternative completions gives an identity with $`M=2^b`$ on that stratum.
* For [late.md](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#parameters-and-observations), use its own parameters $`S=\lfloor N^\mu\rfloor`$, $`0\lt\mu\lt1/8`$ rational, $`m=\lfloor(1-\epsilon)S\lfloor\log_2 S\rfloor\rfloor`$, $`0\lt\epsilon\lt1/2`$. The label is YES exactly for matching strings and a subset of the selected bundles. Fix the seed, experiment bit, selected bundles $A$, query $`T=A`$ and a stem of length $`m-b`$. Advance past this matching stem. There are $b$ free payload bits **followed by a common query table**. Again $`M=2^b`$ and $`E=0`$. This is a separate identity, without the repetition count used in price.md.

For either law take $`P=O(N)`$, $`m/16\le b\le m`$, $`K=\lfloor 2^{b/4}\rfloor`$ and

```math
w=\left\lfloor b/(16\log_2 g)\right\rfloor,\qquad
d=\left\lfloor b/(16(n+1+\log_2 g))\right\rfloor .
```

Here $`n=o(b)`$, so $`H\le2^{b/8}`$ eventually by bounding each summand by $`(Wg)^d`$. Thus the missed mass is at most $`2^{-5b/8}`$ per stratum apart from earlier over-cap histories. Averaging and summing over these cuts preserves exponentially small original exception mass. The groups and old intervals can change with the cut.

The [supervisor's adaptive scan](https://github.com/amcnamara/research-complexity/blob/f75f76dd32d5a1fd7ba3ff6db530b803a35bab73/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-161145-scan.md) develops the common-square mechanism for late.md on a blank tape without a prefix cap. Its interval is relative to the cut head. The overlap counts once. The [fixed wrong columns](https://github.com/amcnamara/research-complexity/blob/6bd4a3e1cee00c44ef095573358437ef8490460d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-162350-columns.md) have additional hypotheses. Greedy squares do not prescribe the wrong column in advance.

## Timing

All the scan and repeated charges begin at their stated cut. At a later cut just before the first distinguishing letter, subtract every already paid move from any earlier lower bound, flooring at zero. For a cut after consuming that letter, subtract also the moves made while holding it. For common ordinal lists subtract the ordinals already reached on that particular execution. Work after divergence is bounded separately by [the remaining-length argument](stream.md) on the uniform model. That bound has no location conclusion.

The last bit can see no work motion at all on either label after expensive preparation, as [the exact full-domain sweep](controls.md#one-deferred-scan-from-the-final-half) shows. Even with the motion at the cut established, a prescribed wrong identity with the same payload and a different selector need not pay the repeated old-edge price. A guessed recognizer can add an immediate rejecting branch, so the deterministic common-square conclusion does not apply to the cheapest such branch.
