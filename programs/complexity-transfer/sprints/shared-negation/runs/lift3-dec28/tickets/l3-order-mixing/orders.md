# Restoration orders on a single physical circuit

Keep the [ordered split host, labels and prices](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), including all trees, requests, matching and the first-core singleton charge. One deterministic nonuniform decision on $P=16v$ raw ports must accept every superset in $U$ of a coherent binary edge assignment and reject every subword in $V$ of a charged common two-entry table column. Price each binary AND, binary OR and unary NOT once, including input complements, with constants, inputs, wires, depth and fan-out free. Use $`B=P^8`$ and $`\ell=\log_2 P`$, $`L=\log_2\ell`$. The lower statements work at $`B=P^a`$ for each fixed $`a\ge1`$, choosing the task constant for this degree. The only lower premises are [induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing).

Fix **one** implementation of size at most $B$ and one topological NOT order. Its actual input digits to those gates give the word $p$ in $[0,N-1]$, earliest most significant, $`N=2^k`$. The word is increasing weakly on the whole cube by positivity at the first difference. Keep $`X=U\cap Z,Y=V\cap Z`$ for the original disagreement of [the regional pair](https://github.com/amcnamara/research-complexity/blob/c2a8a33a1b39995c759ffebb3160e5925fe8435e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). Use $D$ for the actual maximum number of disjoint nonempty integer intervals $(l,r]$ with $`0\le l\lt r\lt N`$ on which no positive circuit of size $B$ accepts $`X_{p\ge l}`$ and rejects $`Y_{p\le r}`$.

As in [the bin argument](https://github.com/amcnamara/research-complexity/blob/4eeb889d80e92dc2236c1330435de82e55fa9838/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interleaved-mixing/grid.md#bins-of-one-implementation), fix $D+1$ consecutive bins of labels, each with a positive price at most $B$ for its two tails. Greedily hit hard intervals at the least remaining right endpoint and cut before each hit. For a singleton, clamp NOT outputs to complemented label digits. Compare the clamped inputs against the label by folding backwards from the final decision, AND at a proposed one and OR at zero. The first mismatch is exact, and a tie gives the true decision. At most the original size is needed. In particular $`D+1\le N`$.

## One cube before the orders

Use the same product throughout, for example [the simultaneous installation](https://github.com/amcnamara/research-complexity/blob/4eeb889d80e92dc2236c1330435de82e55fa9838/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interleaved-mixing/installation.md) with the shared equations [in (10)](https://github.com/amcnamara/research-complexity/blob/4eeb889d80e92dc2236c1330435de82e55fa9838/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interleaved-mixing/opposition.md#private-and-shared-solutions) fixed and all demands required. The program settings, recodings, anchors and all exterior data are fixed. The following [product conditions](https://github.com/amcnamara/research-complexity/blob/4eeb889d80e92dc2236c1330435de82e55fa9838/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interleaved-mixing/grid.md#conditions-on-the-tests) suffice.

* There are $`m=\Theta_a(P/\ell)`$ disjoint tasks. The substitutions have only constants and uncomplemented wires. For each task a top setting dominates both successful donors and failures.
* All combinations of donors and tops are in $X$. One failure among successful settings gives $Y$. Each task needs positive size greater than $`P^{a+6}`$ to separate its donors from failures. The cited construction uses the three premises for this price and placement. There are at most $`2^P`$ possible settings per task.

Choose a law for each task's donor under which every positive circuit of size at most $B$ rejecting all its failures accepts less than $`P^{-4}`$ mass. Repeatedly removing that fraction of the remaining donors if possible would otherwise exhaust them in $`O(P^5)`$ steps. The OR would violate the task price. Take the uniform measure on the surviving set.

Draw the donors independently, start with all of them and restore them to top in the order of an arbitrary permutation. At one step condition on all other donors. The top endpoint of the step fixes a bin without using the changing donor. Its positive comparison rejects every failure of this task by monotonicity of $p$ up to top. Any donor with the same bin as top must pass. Thus each step misses a bin change with probability below $`P^{-4}`$. First union over the $m$ steps, then average over permutations. There is **one** choice of all donors for which a fraction at least
```math
                   \delta=1-mP^{-4}
```
of all orders have strict bin increases at every step. Fix it. Call these orders good. Every task changes some port. Thus the varying raw ports are copies of their corresponding restoration bits. This argument uses randomness only for the proof. It implies $`D\ge m`$.

## Mixed gates and their settings

Take the union of the input cones of the NOTs, cutting each path on reaching another NOT. Color each varying raw input by its task, discarding fixed inputs for this classification. Call a binary gate mixed if its cut cone has at least two colors. This definition is conservative even if the physical count also includes paths through NOTs. Let $b$ be the number of these physical mixed gates, one copy per gate identifier. In any one cut cone and setting substitute constants for the stopped NOT outputs. This makes every gate positive on the donor cube.

Along the given order a positive signal is constant or changes once, with **name** the task at that step. Order the names by change time, with constant one first and constant zero last. AND takes the later name and OR the earlier. This is the comparison argument of [the scalar test, (4) and (5)](https://github.com/amcnamara/research-complexity/blob/bebf12892817f067257e45f041841657aaf0d03c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-decoder/price.md#when-only-the-actual-not-inputs-are-evaluated). At a pure gate the name is free to reconstruct. Evaluate on both endpoints of the one varying coordinate. Even a pure function controlled by many stopped NOTs is constant or that same coordinate in each specialization.

For a mixed gate $e$ put $`J_e`$ equal to the stopped NOT indices reaching it. In a requested set of clamped evaluations let $`a_e`$ be the number of distinct restrictions of their settings to $`J_e`$ in cones using $e$. A fixed restriction induces identical child signals on the entire donor cube. One child bit per distinct restriction suffices to recover the gate's name. Trace each requested cone, with shared subproblems identified by the physical gate and this restriction. The record order is fixed independently of the permutation once the requests are given. Child names and chosen bits determine the parent name in topological order. No bit is needed for a constant input, equal names or a comparison already decided by previously recovered inequalities.

## Attained words and branching positions

For a good order let $`w_0\lt\cdots\lt w_m`$ be its actual words. The two endpoints are fixed across all orders. For adjacent words take their **first** differing digit, freezing its previous NOT outputs to the complements of their common prefix. Its producer changes at precisely this restoration, since it is positive after freezing and has the correct values at both endpoints. The names of these $m$ producers in order therefore reproduce the entire permutation.

Let $C$ be the maximum of $`\sum_e a_e`$ over these requests for a good order. The count with the actual binomial cost, rather than paying $N$ bits, is
```math
             \delta\,m!\le
             \binom{w_m-w_0-1}{m-1}\,2^C
             \le\binom{N-2}{m-1}\,2^C .
             \qquad (1)
```
At $`k\le\lceil\ell\rceil`$ that cost in bits is at most $`mL+O_a(m)`$ since $`N\le2P`$. At $`k=\ell-L+O_a(1)`$ it is $`O_a(m)`$. In particular on some order at least $`(1-o(1))m\log_2 m=\Omega_a(P)`$ distinct mixed gate and setting pairs are necessary. A sum of $`a_e`$ is a **use** count. It does not pay for copies in the original circuit.

A second code links these uses to $D$. In the binary search tree of word values each internal node represents the cut between its two children. Its digit and prefix are fixed. A transition's first difference is such a node. Its cut lies between the two words, so all selected cuts are distinct and occur in increasing order. Take the $D$ bin boundaries and all their ancestors in that tree. Write $R$ for the number of resulting nodes. Each selected first difference belongs to this list since the two words have a bin boundary between them. Hence
```math
 \delta\,m!\le \binom{R}{m}\,2^C,\qquad
 R\le\sum_{j=0}^{k-1}\min(2^j,D)
       \le D(2+\log_2(N/D)).
 \qquad (2)
```
For the last inequality sum the powers up to level $`\lceil\log_2 D\rceil-1`$, then use $D$ per remaining level. Only the selected nodes are requested, sorted by their cuts. They determine all the necessary clamps. Equations (1) and (2) also hold with $C$ replaced by a uniform bound on the number of actual binary choices in a deterministic reconstruction tree for each fixed request list. Adaptive record lengths incur no extra term since the leaves form a prefix code.

For example with $`s=\log_2 m-C/m`$, (2) gives
```math
        D(2+\log_2(N/D))=\Omega(m\,2^s).
        \qquad (3)
```
At $`k\le\lceil\ell\rceil`$ the parenthesis is $`O_a(1+L)`$, so even $`2^s/(1+L)\to\infty`$ would force an unbounded interval gain. The same reasoning works for arbitrary $k$ using the displayed scales. The endpoint and midpoint conditions will be sharpened below.

## Two sets suffice for a list of choices

Consider $m$ specified nested expressions, one per step. Each is a sequence of known **names**, tested as bits on the chain, joined by AND or OR to the remaining expression to its right. A constant ends it. Suppose expression $i$ changes on step $i$ of an unknown permutation. Each has a first occurrence of its changing name that can act as the trigger. More precisely walk down the expression while its leading bit does not change at the step. Its old and new values must be neutral for the operation, and the suffix must change. Stop at the first changing leading bit. For an OR trigger, every earlier OR position in this expression must contain a name changing **later**, or constant zero. For an AND trigger every earlier AND must contain a name changing **earlier**, or constant one.

Mark the set of steps using an OR trigger and the set of names used at those steps. These have equal cardinality. Decode the OR steps backwards. For each take the first OR name in its marked set still unused, ignoring constants. Any earlier marked name in this list must have been used on a later step and already removed. Decode the remaining steps forwards, taking the first AND name among the still unused unmarked names. This recovers all steps regardless of ties elsewhere, arbitrary lengths, fan-out or changes of direction across lists. The two sets together take at most
```math
                      \sum_j\binom{m}{j}^2=\binom{2m}{m}
                      \le 4^m
                      \qquad (4)
```
possible records. No choice of one among $k$ digit positions has been charged per step.

## A direct tradeoff with the actual hard intervals

Record only the visited **bins**. The first and last bins are fixed, so this uses at most $`\binom{D-1}{m-1}`$ possibilities. Take as the comparison on step $i$ the threshold at the left endpoint of the destination bin. In the positive cut comparison to that fixed word, every earlier NOT output is set to its proposed complement. Fold the resulting $k$ producer bits back from one, AND at a proposed one and OR at a proposed zero. This computes the exact comparison on all raw inputs by the first difference rule. Its value changes on the desired step, including if the transition skips many labels.

Use $`C_{\rm bin}`$ for the maximum $`\sum_e a_e`$ on a good order when requesting these $m$ evaluations of **all** producer bits. One threshold uses only one setting per gate. With those names supplied the nested expressions just proved sufficient give
```math
              \delta\,m!\le
          \binom{D-1}{m-1}\binom{2m}{m}\,2^{C_{\rm bin}},
          \qquad
          D\ge c\,m^2\,2^{-C_{\rm bin}/m}.
          \qquad (5)
```
Use $`\binom{D-1}{m-1}\le(eD/m)^m`$, $`m!\ge(m/e)^m`$ and any sufficiently small absolute $`c\gt0`$ for large orders. The same estimate holds if a positive network already supplies every bin-boundary threshold at the price of its shared name bits, in which case the two sets are unnecessary. A still smaller exponent in (5) is allowed whenever the comparisons can be expressed directly as the indicated lists of recovered names.

For $`1\le f\le\ell`$, a uniform description cost $`C_{\rm bin}\le m(\log_2 m-\log_2 f+O(1))`$ implies $`D=\Omega(P f/\ell)`$ and $`k\ge\ell-L+\log_2 f-O(1)`$. This covers every unbounded gain, the midpoint at $`f=\sqrt\ell`$ and the endpoint at $`f=\ell`$. An estimate of the form $`C_{\rm bin}=O(m)`$ would even need $`D=\Omega(m^2)`$ and so cannot occur with $`k\le\lceil\ell\rceil`$. Without restricting the settings, (5) is a lower bound on the information from the clamped computations. A bound on the distinct physical gates requires a way to control their repeated use.
