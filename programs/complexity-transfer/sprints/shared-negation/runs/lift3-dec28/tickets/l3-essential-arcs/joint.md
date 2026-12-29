# Almost every pair of changes fails together

The [recovering selector](recovery.md) tolerates either constant separately at every designated arc. Choose any one perfect matching from its $r$ sources to its $r$ targets. Under the same three lower premises, at logarithmic width and growing $r$, among its $`\binom r2`$ pairs of arcs only

```math
                          O(r\log_2 r)                           \qquad (11)
```

can be replaced together by **any** choice of two constants and keep the answer correct on the residual. This is a statement about the installed circuit with other uses unchanged, and therefore also applies to preserving both full closures. It is separate from the comparison with arbitrary redesign. Here we use only the recovery construction and [the two counting arguments](matching.md), without any stronger theorem on jointly missing paths.

## A common sequence for the first and second changes

Order the matching by target position $j_a$, and let $i_a$ be the source. Fix the earlier and later constants $c,e$ respectively. Call $a,b$ admissible if the joint change succeeds on the residual, with

```math
                  j_b\gt j_a+h.
```

Only $rh$ pairs are lost to this spacing requirement. Partition the matching in any way into $A,B$. Count only admissible pairs going from $A$ to $B$. This prevents a later test from reading a first intervention at its own target. At the end averaging over partitions loses only a factor four.

Use the interior raw weight interval whose ranks have payload prefix 0001. It is consecutive by the ordered list, has length at least $`(3/4)g2^{m-4}`$ in weights and lies above $3P/32$ up to rounding at the lower end and below $`(P+g)/2`$ at the upper end. These ranks are complete. They satisfy the hypotheses of the [interior placement](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd` with a fixed positive margin.

Apply the [common descent](descent.md#positive-guards-make-every-trial-descend) to the honest circuit, all first changes in $A$, and the admissible two-change trials under consideration. There are $O(r^2)$ versions, each with at most two extra positive cone copies if needed. Use the sum of their guard prices, OR gates and one extra honest guard to set the task price. This is a fixed polynomial. The guard argument allows repeated target names between versions, since it does not use the collision step. The chain has distinct honest ranks and therefore a set $T$ of distinct payloads with $`|T|\ge\delta 2^m`$ for some fixed $`\delta\gt0`$. Indeed the placement gives order $`P/\ell`$ points, $`g=\Theta(\ell)`$ and $`2^m=\Theta(P/\ell)`$.

Keep each **effective** first trial at each chain point and put its displayed word into $S_1$. This is an injection by [equation (2)](descent.md#at-most-one-effective-incidence-per-word-and-polarity). Similarly, at most $`N=2^k`$ point and pair incidences can have **both** changes effective. For clarity, at a common displayed word $w$ the two ordinary producer vectors have the same number of ones. Each differs from $w$ just at the two targets, replacing $c,e$ by $1-c,1-e$ respectively. The vectors are ordered because the raw points lie on one chain, hence they agree. The two differing positions identify the trial. Within a trial all chain words are distinct. This works also for opposite constants.

## Enable a prediction only for a successful continuation

In a first trial (8), its target $j_a$ is the first target at which the displayed bit is followed by $h$ copies of its opposite. No earlier such block ending strictly before the changed position or ending exactly there can pass, by the first $h-1$ honest places in (7). A block starting earlier and ending later contains both the changed bit and its opposite among the proposed copies. Thus once this block is complete, the index $a$ can be read **from the prefix**, before every later target under consideration.

For $e=1$ use the word order as written. For $e=0$ complement displayed words and reverse the raw order, as in [the reverse count](matching.md#successful-predictions). The block test is invariant under complementation. At $j_b$ for $`b\in B`$ enable prediction (5) on $S_1$ only when a first complete block has identified $`a\in A`$ in the strict prefix and $a,b$ is admissible. This is a prefix rule on the whole word cube.

Two details allow the same counting proof, even though $S_1$ comes from different trials.

1. An error for (5) compares two first-trial words whose first difference is at the **source** $i_b$. All sources precede every target and are unmodified. Hence these two raw points must be in the indicated order, by that honest prefix. At the witnessing point, the input at $j_b$ is ordinary because only an $A$ target was changed. The comparison therefore forces a change at $j_b$ in the admissible joint trial. The first change remains effective by its earlier position. The two-change injection bounds the number of these errors by $N$.
2. At an enabled double one in the oriented words, an abstention still permits erasing the source. In the collision argument the other word is just a member of $S_1$. It need not have the same earlier trial or the same continuations. Its existence would have triggered (5) at the **enabled** word. Thus these erasures still inject outside $S_1$.

By the conserved sum, correct predictions number at most $3N$. The total enabled double ones are at most $4N$. In original coordinates they count $`w_{i_b}=w_{j_b}=e`$ after an effective first intervention.

## Many first interventions see both signs

On a dense subset of the payload cube, among disjoint pairs of bit positions, at most constantly many pairs can see a prescribed pattern on fewer than one eighth of the subset. Indeed, for $t$ such exceptions the count under the uniform cube has mean $t/4$ and variance $3t/16$. If the subset has density $`\eta`$, Cauchy–Schwarz gives $`\eta t/8\le\sqrt{3\eta t/16}`$, so $`t\le12/\eta`$. Positions and patterns can be chosen separately for every application.

Apply this to $T$ with first pattern $`(c,1-c)`$ at $`(i_a,j_a)`$. For $c=0$ the first intervention always changes the target on this pattern. For $c=1$ flip the two specified bits of the payload, obtaining an earlier label as in [the effectiveness proof](recovery.md#the-interventions-are-effective). Its prefix remains 0001. It is included unless one of the validity windows becomes constant. At most $2(h-1)$ windows can be affected, since each of the two positions lies in at most $h-1$ cyclic windows. Flipping a fixed pair permutes the full payload cube. Thus the exceptional fraction for each fixed $a$ is at most $`2(h-1)2^{2-h}=o(1)`$ in the full cube. This is uniform in $a$. For all but $O(1)$ first indices, the payloads with an effective first intervention therefore have density at least $`\delta/16`$.

For each such $a$ and each admissible $b$, the two tested positions of its displayed word read the payload positions $i_b$ and $j_b-h$ by (8). For fixed $a$ these pairs are disjoint, since $`j_b-h\gt j_a`$ is after every source. Apply the same dense subset bound to these positions on the payloads with effective first intervention at $a$. Except for $O(1)$ later indices per $a$, each admissible pair contributes $`\Omega(2^m)`$ enabled double ones. As $`N=2^{m+h}=O(r2^m)`$, the total number of admissible pairs across the partition is $O(r)$, including exceptions.

Average over partitions, sum over all four choices of constants and restore the at most $rh$ nearby pairs. This proves (11). Each of the other pairs fails in **all four** trials on the full promise, although each individual change is harmless on the entire raw cube. The offending raw input may vary. A first changed producer on a chain is never itself treated as a wrong final answer.
