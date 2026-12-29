# A common order against translations of an intact band

**Candidate · circuit.** Freeze [the physical comparison, installation and original residual](activation.md#physical-comparison). Here is one full decision of size $`O(P^7)`$ with $`k=\ell+O(1)`$ actual NOTs. Even after seeing the circuit, changing the control assignments and choosing the locations of the intervals, **at most 127 disjoint intervals** can receive the translations specified below. For one kind of transport a single cut suffices. The bound rules out obtaining even the baseline count by repeatedly moving a whole such band. It places no upper bound on $D$ obtained from arbitrary new hard tasks.

We distinguish an actual hard interval from a reduction proving hardness there. This result concerns reductions. In particular the starting band can be granted at an arbitrary price without defeating the obstruction.

## Source and transport

Use the 64-cycle rank $R$ of [the previous test](activation.md#one-installation-many-permissions). Take any integer band $[a,z]$ with $`F\le a\le z\le N`$, of width $g=z-a+1$. This includes the rank intervals for the interior bins in [the earlier translation](../l3-certified-windows/translation.md#moving-a-whole-comparison). Use the full set of exact permission words with the independent prefix $j$ of exterior switches. Require (1) on the band. Equivalently for the obstruction one can require both old tails, success at $`R\ge a`$ and failure at $`R\le z`$. The tests below lie on one common rank inside. The source may also be just **one** of the three large controls, the others pinned to make it the decision as in (2). Its inputs are all its permissions and that prefix. The active permissions enter as raw positive wires. Presence of extra compatible exterior words or the two generated closures only adds requirements.

The receiving comparison is always on $`X_{p\ge l},Y_{p\le h}`$ for the **new actual** word $p$, at the literal price $`S=P^8`$. A direct transport sends every required success of the source to the former and every required failure to the latter by one map of constants and positive wires. This would transfer a price strictly above $S$ at zero overhead. The map need not preserve order within a sign or hit $[l,h]$ on either sign.

We challenge the following larger class as well. A positive circuit with $A$ ordinary gates may use $m$ calls of any positive separator of the receiving tails. Its conclusion on the source must hold for every such separator, without a size proviso on correctness. The same separator may answer all calls, even if the queries are different. This includes a proof from the tail promises alone. All wires into those calls must be produced by the circuit. A proof assuming cheapness to infer an **extra semantic property** of the oracle has a different hypothesis. If a proposed separator has $s$ gates, $A+ms$ is the unshared implementation allowance. Identical gates can be counted once, in particular when inputs coincide. Multiple calls at $S$ give no automatic $S$ substitution. We exclude even some uses that would overspend this budget.

Write $`n_B`$ for the number of permission ports of each large block $B$. It is $`\Theta(P)`$. Mark $r$ distinct reserved sockets in different owners of each, and mark the permission for the nonzero pair $(1,1)$ at each such socket, using two fixed cycle labels zero and one. Here $`1\le r=o(P)`$, usually $`\lfloor c\ell\rfloor`$ for fixed $`c\gt0`$. Use the two counts $`m_B,u_B`$ of all enabled permissions and enabled marks, of capacities $`n_B,r`$. Even on arbitrary physical queries these counts mean the very same sets of raw ports.

* **Separate counts.** At each call at least one count of a free source block changes by at most one quarter of its capacity. The choice among blocks and counts can depend on the input and call. In particular a translation preserving the data of one chosen control can change **every other port**. Whole-permission permutations, changes of many entries, arbitrary control sweeps, all choices of the padding and positive shifts computed from earlier answers are permitted subject to this single constraint. For a single free block either of its two counts suffices.
* **Total count.** Alternatively, on the joint source, at every call the sum of the three permission counts changes by at most a quarter of its capacity. This includes arbitrary permutations across all three blocks together.

These conditions need hold only on the actual queries of the particular valid separator used in the proof. In the first case with fewer than $`c_0P`$ ordinary gates, where $`c_0\gt0`$ is fixed and small, the 127 bound holds for $`m=o(\sqrt P)`$ nonadaptive calls, and even for adaptive calls if $`2^m=o(\sqrt P)`$. In the second case **any** number of calls with that ordinary budget gives the single-cut bound. Larger ordinary circuits will give [a positive decision by substitution](#what-a-transport-would-compute). These tests impose no restrictions on the circuits separating the receiving tails.

## The physical implementation

Compute the bit $H$ testing whether the total count is at least half capacity. Its complement costs one NOT. Next make six NOT inputs, one per separate count $m$ of capacity $b$, by

```math
       [8m\ge5b]\lor\big(\neg H\land[8m\ge3b]\big).                \qquad (5)
```

All comparisons have positive threshold tables costing $`O(P^2)`$ altogether. Encode the actual seven inputs as the integer $C$ with $H$ first. The six positions may be ordered arbitrarily. The first differing bit proves monotonicity of $C$. To test $C$ against any constant prefix, use $H$ and the six thresholds corresponding to its **guessed** first digit. A first-digit mismatch decides independently of the others. Thus each comparison has a positive implementation, including when the selected branch of (5) changes. A strict and a weak comparison need only the same seven linear thresholds and a constant number of binary gates.

Take $`p_0=\lfloor R/7\rfloor`$. In the form of [the raw summand experiment](../l3-certified-windows/raw.md#the-actual-label-and-price) at `b1ecab80017e7723e527e53c65800afd5c4cfe4a` set

```math
                 q=p_0+|x|+b(x),\qquad d=q-p_0 .                   \qquad (6)
```

Here $x$ is the entire raw input, $b$ is an increasing count of range $O(P)$ with paid positive cuts. The explicit choice below costs $`O(P^2)`$. One may additionally include the parent's $wT$ and other increasing slack with joint range $O(P)$ and joint positive price $`O(P^7)`$, with the same obstruction. The reversal example uses (6) alone.

Choose $M$ a power of two with $M/2$ strictly above the maximum of $q$ and $M=O(P)$, taking $`M\ge 4P`$. Define $`b_C=0`$ for $C=127$ and $`b_C=M/2-\lfloor P/2\rfloor`$ otherwise. The actual order will be

```math
                 p=MC+q+b_C,\qquad 0\le q+b_C\lt M .                \qquad (7)
```

Use the two rails of the first seven bits to compute all flags for $C$. At each comparison in a padded binary search for $`q+b_C`$, select the positive $q$ threshold shifted by the flagged constant. Use the OR of the flagged node comparisons as that depth's NOT input, one NOT per depth, and both polarities for the child flags. In particular the first suffix NOT uses all the prefix flags. The suffix order is fixed by dependence and every permitted order puts the seven inputs before it. Permuting the six changes only their integer coding, since $C=127$ is invariant.

For each $i$ buy the [positive decision on one old level](../l3-window/proof.md#price-including-selection) $`G_i`$ at cost $`O(P^6)`$, $`O(P^7)`$ jointly. At a flagged prefix and suffix leaf, subtract the known offset from that leaf index to get $z'$. Return

```math
                \bigvee_i\big([p_0\ge i]\land[d\ge z'-i]\land G_i\big).
```

Only $`i=p_0`$ passes on the actual leaf. All threshold additions, lookup, gating and selection require $`O(P^2)`$ further gates by unary tables and fan-out. This proves the stated physical price and exactly $`7+\log_2 M`$ NOTs. Every raw addition strictly increases (7). An increased prefix dominates the suffix and at a tied prefix the raw weight increases. No answer outside the promise is used for correctness.

### Different comparisons at every shift

Write $`s_i`$ for switch $i$ of the prefix of length up to $N$. Choose two lists of permission bits $`a_i,b_i`$ of length $`\lceil\sqrt N\rceil`$ each and two more $e,f$, each at its own unmarked reserved socket of a large block. Use a distinct pair $(i(t),j(t))$ for each $`1\le t\le N`$. In (6) take

```math
              b(x)=e+2\sum_{t=1}^N s_t a_{i(t)} b_{j(t)} .
```

Products are AND gates. To see strict reversals, at each chosen socket let the optional bit be one corner of a two by two rectangle on the two cycle coordinates. Keep the other three present. Their three incidence columns sum to the fourth over the binary field, including the socket total. The tuple vertices and the corresponding cycle cell trees are in one group, so no projected rank or feasibility changes. All other permissions may be kept at top. At any one length compare just the two bits for pair $t$ turned on against just $e,f$ turned on. In both cases the counts (5), raw weight and old rank agree. The first choice has contribution $0$ before switch $t$ and $2$ after it. The second contributes $1$ throughout. Every two distinct prefix lengths thus give different orders on active assignments, with the same circuit on every shift. The reversal also works with failures caused elsewhere. It does not certify hardness.

## What a transport would compute

Consider any $(l,h]$ missing all 127 integer cuts $iM$, $`1\le i\le127`$. Both endpoints lie in a single prefix $c$. At the common boundary the left endpoint of the half-open interval is excluded, as required. There exists a valid positive tail separator of the form

```math
           [C\gt c]\lor([C\ge c]\land T),                          \qquad (8)
```

where $T$ is any positive full separator, for example the finite OR of the row terms. For a required success, $`C\ge c`$, and for a required failure, $`C\le c`$. This uses both tails even if neither extremum occurs in that prefix. No size estimate for $T$ is needed.

Call a free count low at most $1/16$ of capacity and high at least $15/16$. Take the profile **opposite every separate guessed bit** of $c$ on the free blocks, using low opposite a one. At a call one count is retained within a quarter. Its query value is below $3/8$ or above $5/8$ of capacity in the prescribed direction, even if the first digit has changed. Thus $`C\ne c`$. Substitute just $`[C\gt c]`$ in every call. Induction on the acyclic circuit gives exactly the same answers as (8) on this profile. This works with calls into unrelated inputs, changes of the retained count between calls, ties elsewhere and arbitrary intermediate sharing. No identification of a particular surviving task on the receiving side is necessary.

The resulting circuit on the opposite profile is **positive**, of size at most $`A+O(mP^2)`$. It requires no copy of $T$. In the total-count case it suffices to miss the single cut $64M$. Clip by the first digit alone. On the opposite total profile **all calls can be replaced by a fixed constant** at cost zero even when adaptive. The price is $A$. In either version the new circuit agrees on every source input on the stated profile, on both tails if those were required. There is no inference from the existence of a small packing alone. The reduction to a missing cell is essential.

## One opposite profile contains a parity cube

Use any prescribed low or high choices for the separate counts of the free blocks. For total count give all three the same weight choice. Make one block $B$ active for the decision. Even with the specified profiles each other free block can be made successful or failed at will. For success enable the zero tuple at every socket. Give each marked permission its prescribed value. For failure leave one additional unmarked socket empty. To attain high density turn on all other permissions, respecting those pins. For low density keep only the required ones. The alphabet $`2^{32784}`$ makes even one tuple per socket a tiny fraction and $r=o(P)$. Excluding one more socket changes only a bounded number of entries. Use these choices in (1) to select $B$, taking the small trials at top as needed. On an isolated source keep its old anchors.

Inside $B$ take a tree on $`n=\Theta(P)`$ unmarked sockets with at least two vertices, using a sufficiently small fixed fraction of the sockets. Indeed the socket graph is a bounded-degree expander by [rounding socket cycles](../l3-short-bands/band.md#model-and-placement) and the retained owner expansion. Deleting $o(P)$ marked sockets leaves a component missing only $o(P)$ vertices by summing the expansion of the smaller components. Take an initial connected subtree there. Use only two symbols zero and one along its edges and pin every other label at a tree vertex to zero. For each tree vertex $u$ retain exactly the tuples of parity $`x_u`$ on its tree incidences. Here the $`x_u`$ are independent bits. Every permission on the tree is a constant, a bit or its opposite. This is an analytic restriction, with no free complemented inputs to a physical circuit. Off the tree allow the zero tuple and set density and marks as before. Tree sockets count at most $1/32$ of the permissions by choosing the fraction small enough. This leaves room on either side of $1/16$ and $15/16$.

A feasible coefficient choice at demand one induces a single binary value at each tree edge by its label-one sum. Odd total at every socket gives the indicated local parity. Conversely an even sum of the $`x_u`$ permits such edge values by eliminating leaves. Their coherent tuples on the tree and zero tuples elsewhere succeed. Thus the required sign flips on **every** cube edge.

The whole $R$ at zero padding is independent of $x$. Every group with tree sockets omits some tree vertex since the group bound is fixed. For one change at $u$ in that group follow the tree up to the first edge leaving the group. Swap labels zero and one along that path. At an internal path vertex this toggles two incidences. At $u$ it toggles one. This is a bijection of the permitted coefficient systems in the group before and after the change, preserving demand and acting by a coordinate permutation on the boundary. To verify the last point, all cycle cells and tuple vertices of one owner lie in one group. Each link has one edge per label between its halves in the split construction. Inside a group eliminate the parity trees, producing exactly the matched marginal equations on internal cells, and the marginal as the bit on a cut half. All other incidences there are pinned zero. The swapped labels therefore just permute cut coordinates irrespective of the shapes of the two trees. The same claim holds on the unit tree by preservation of the total. Groups without the changed socket have unchanged local lists. These are properties of the [actual ordered grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets), with no global permutation of the host. The proof also works for the isolated $`\rho_B`$.

Call that rank $`R_0\le F`$. Use the **identical** prefix length $`a-R_0`$ for all $`2^n`$ settings. It is available by the margins, and the paid-for placement gives $R=a$ throughout. In particular neither conditioning on a favorable draw nor choosing a padding length separately by sign is needed.

## Cost of simulating calls on that cube

For a raw linear threshold of the literals of $n$ independent bits, at most a $`1/\sqrt n`$ fraction of the undirected cube edges are bichromatic. Combine repeated coefficients and reverse coordinates of negative coefficient to make the threshold increasing. On uniform independent signs $`Z_i`$ write $f$ for its output coded as a sign. Its influence in coordinate $i$ equals $`\mathbb E[Z_i f]`$ by conditioning on the other signs. Sum and use Cauchy–Schwarz with $`\mathbb E[(\sum_i Z_i)^2]=n`$. Total influence is at most $`\sqrt n`$. Dividing by $n$ proves the bound, including constant thresholds.

Mark each raw variable used directly in an ordinary gate and also a possible direct output variable. Fix these at any constants. At least $n'=n-2A-1$ independent bits remain, and the answer still changes on every remaining edge. When $`A\lt c_0P`$ for a sufficiently small fixed $`c_0`$, we have $`n'=\Omega(P)`$. Choose the constant uniformly over the three pieces. After the fixing, every ordinary gate is a function only of earlier call answers and constants. At the first answer that differs on two neighboring inputs, fix those common earlier answers. Each of the seven threshold tests for the simulated call is now a linear threshold of raw literals. They may have repeated inputs and coefficients of either sign. At least one must differ. Taking the union over the histories before the calls gives the necessary conditions

```math
          7(2^m-1)\ge\sqrt{n'}\quad\text{or respectively}\quad
          7m\ge\sqrt{n'}\ \text{for nonadaptive queries}.           \qquad (9)
```

Indeed at depth $i$ there are at most $`2^i`$ answer histories, and the edge bound applies on the **whole** cube for each fixed history. There is no assumption of independence after restriction. With constant replacements for total count there can be no changing edge. This proves both packing obstructions. In particular a direct wire translation has $A=0,m=1$ and fails outright. The proof handles source and target tails by actual required signs. It does not use an inequality about the relative order of two row labels.

## The old compensated grid on this same circuit

On the [fixed-witness positives versus all negatives, and vice versa](../l3-certified-windows/bypass.md#the-exact-changing-tops-and-controls) use the parent's positive tests on all old bins of width $`w\le c\ell`$ for logarithmic trials. Lift them to $q$ by [formula (12)](../l3-certified-windows/raw.md#both-tails-for-the-same-new-word). For clarity, on $`q\in[l',h']`$ use the OR over $i$ of the old clipped test at $[l'-i,h'-i]$ masked by $`[d\ge i]`$ and $`[p_0\ge l'-i]`$. The true $i=d$ passes and every passing index is valid in the old bin. Force acceptance above $h'$ and rejection below $l'$ by the $q$ cuts. Empty intersections use constants. For a bin inside a prefix of (7), subtract the corresponding constant, then clip by (8) with this test in place of $T$. These calculations use $`O(P^7)`$ jointly, allowing even the earlier raw slack. Thus the 127 cuts and multiples of $w$ within each prefix hit all hard intervals on either of those two families. This applies when one whole side of a comparison is covered as in that result.

This grid can change both raw weights and several compensated scores. It gives $`\Theta(P/\ell)`$ disjoint hard intervals in the fixed-control case by the [original hard product](../l3-certified-windows/bypass.md#price-packing-and-one-decision-on-the-covered-words) and no larger order there. Use $`m_{\rm path}=\Theta(P/\ell)`$ direct trials, prefix depth zero, $`W=\alpha=1`$, the actual $`k=7+\log_2 M`$ and zero conditioning cost. There is no conflict with (9). These paths use **different restricted hard tasks**. Each leaves out most of the large block.

## Effect of redesign

A shorter full circuit, if found, can also be preceded by (5). For example complement all seven prefix inputs, use the flags of their exact values to gate the first old NOT producer and share its output and every subsequent gate. For a nontrivial branch dependence one can instead interleave the old NOTs with the choice of a one-position delay on one branch, using one extra suffix position. In the latter case prepare the seven input tests first. Use an AND of the seven complemented bits to signal the all-zero prefix and an OR of the seven input bits for the other branch. At each suffix position choose between an undelayed and a delayed producer with these flags. Use **two** copies of the positive gates. Each copy takes the shared NOT outputs at its own positions, using the earlier position on the undelayed branch and the next position on the delayed branch. Missing producers are zero. Gate the final results with the two flags and OR. This is acyclic since, in each copy, all NOTs used by a producer have earlier positions than the one it supplies. This costs at most $`2s+O(P^2+k)`$ at source size $s$, and $k+8$ NOTs. The simpler gating version costs $`s+O(P^2)`$ and $k+7$ NOTs by using the OR of the seven complemented bits together with the all-ones input flag as an always true enable. This version is explicitly redundant. The delayed version uses the same method as [branch synchronization](../l3-packed-drops/synchronize.md#full-physical-circuit-and-label-set). The cut obstruction needs only the leading tests. It survives either construction and any intervening bypasses after these tests. A saturated source may need degree above eight, and a redesign removing the prefix is allowed. No argument assumes an optimal implementation keeps these particular measurements.
