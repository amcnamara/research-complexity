# The same obstruction for every fixed bound on the number of occurrences

This strengthening is separate from [the direct two-use argument](thinning.md). The constants here can grow very rapidly with the cap. There is no estimate uniform in a growing cap.

**Claim.** For each fixed positive integer $a$, the area inequality (2) holds for projections using at most $a$ occurrences per name. In fact a bound on the **designated site names** in [the test](switches.md) suffices. The remaining slots are pinned in each local experiment.

## Induction for one collection of disjunctions

Use a bipartite graph of maximum degree three with fixed pins and $`m\ge1`$ groups of $l$ options. Each option is a bundle of one to $a$ distinct marked edges, disjoint from all other bundles. A bundle is made available as a whole. Assume every perfect matching meets each group and every choice of one option per group admits a matching using only the selected bundles among the marked edges. We claim that for some constants $`l=l_a,\eta=\eta_a\gt0`$ there are disjoint paths for at least $`\eta m`$ groups, each joining endpoints of two different options in its group.

For $`a=1`$ use two options and [the parallel-edge proof](clean.md#a-disjoint-path-for-every-shattered-pair) on all groups. For larger $a$ set $`k=l_{a-1}`$. Choose a small constant $`\epsilon\gt0`$ as specified below, let $`u=\lceil\epsilon m\rceil`$ and take $l$ sufficiently large in terms of $`a,k,\epsilon`$.

Fix $u$ groups. For each matching meeting each of those groups in **fewer** than $a$ edges, record in each such group the nonempty subset $E$ of marked edges actually used there. Ignore other groups. Discard the word if some $E$ uses more than two options. Such a word cannot survive a narrowing to two options in every group. The support of the symbol $E$ is the set of its one or two option indices.

Call a set of coordinates shattered when one can prescribe $k$ symbols on each of them with pairwise disjoint supports in that coordinate, and every combination occurs after projection onto those coordinates. If at least $`\delta u`$ coordinates can be shattered for $`\delta=1/(4k+2)`$, keep only those groups, deleting from them every marked edge outside their specified symbols. Make all edges of the other groups auxiliary and available. The new bundles are the specified edge subsets. They are disjoint, have size at most $`a-1`$, and satisfy the two matching assumptions by shattering and deletion. Apply induction. A path joining different new bundles connects different original options by disjointness of supports. This gives at least $`\eta_{a-1}\delta\epsilon m`$ groups.

## A count when shattering fails

Independently keep a uniform pair of options in each group. Give a symbol $E$ weight equal to the probability its support survives and a word the product of those weights. Write $`M=2^{2a}`$. In one coordinate the sum of all symbol weights is at most $M$, since at most that many subsets lie in the two chosen bundles. There are at most $`M l^2`$ possible symbols. If a family of symbols lacks $k$ disjoint supports, a maximal disjoint subfamily covers a set of at most $`2(k-1)`$ indices meeting every support in the family. The retained pair hits this set with probability at most $`4(k-1)/l`$. Thus the total weight of the family is at most $`4(k-1)M/l`$.

Let $`W(j,d)`$ bound the sum of word weights on $j$ coordinates for any family whose largest shattered set has size at most $d$. Project off the last coordinate. For each prefix the extension symbols either lack $k$ disjoint supports, or include such a specified tuple. In the latter case charge their total weight of at most $M$ to the tuple. For a fixed tuple the prefixes admitting it have dimension at most $`d-1`$, since otherwise the last coordinate could be appended. Allowing overcount, we may take

```math
W(j,d)\le (C/l)W(j-1,d)+C l^{2k}W(j-1,d-1)
```

with $`C=\max\{4(k-1)M,M^{k+1}\}`$, where the left side denotes the supremum. Start with $`W(0,d)=1`$ for $`d\ge0`$ and $`W(j,-1)=0`$. Expanding gives

```math
W(u,d)\le (2C)^u l^{-u+(2k+1)d}\le (2C/\sqrt l)^u
\qquad (d\lt\delta u).
```

If every set of $u$ groups fails the shattering test, the probability of **any** surviving word on **any** such set is at most $`(2Ce/(\epsilon\sqrt l))^u`$. Fix $l$ making this less than one. Retain a choice of pairs with no such word. Every matching now uses at least $a$ edges in each group apart from fewer than $`\epsilon m`$ exceptions. In particular this counts mixed matchings, which may use a proper subset of both options. Restricting the count only to pure choices would leave a gap here.

## Why the rank argument works for these bundles

Use [the proof with two choices](rank.md) with the following changes. Fix a prime $`p\gt a`$. The two initial pure witnesses each use at most $a$ edges per group, hence use all $a$ edges of the chosen bundle except in fewer than $`\epsilon m`$ groups. Keep groups full in both witnesses. Use incidence columns summed over each of the two bundles modulo $p$. At most $`4am`$ contracted rows have marked endpoints.

For the merging test ideal nonzero probability is still at least half on each bad row. Fewer than $`a\epsilon m`$ marked edges can be missing from the new pure witness. Each merger step with more than $`m/4`$ bad rows decreases the active count by more than $`m/16-a\epsilon m`$. Take $`a\epsilon\lt1/32`$, so the final list has $`Q\le Q_*=128a+2`$ entries.

A kernel coefficient $`c_i`$ gives residue $`a c_i`$ in the sum over the two bundles, nonzero for nonzero $`c_i`$. The same cycle rounding uses representatives $`0,\ldots,p-1`$ and division by $p$, giving a lift bounded by $`p-1`$. Use perturbations of magnitude $`1/((p-1)Q)`$ and positive deficits below $a$. Their sum on a matching is at most $`a\epsilon m`$, so the support of every kernel vector has size at most $`2(p-1)Q a\epsilon m`$. Choose $`\epsilon`$ also satisfying

```math
(2+2(p-1)Q_*a)\epsilon\lt1/4 .
```

After dropping at most $`m/4`$ bad rows the common rank again exceeds $`m/2`$. Reading disjoint paths as in (8) proves the induction with $`\eta_a=\min\{1/2,\eta_{a-1}\delta\epsilon\}`$.

## Returning to space

Apply this to physical occurrences of the $`l_a`$ fixed site flags in each local group. Appending edges to left anchors costs congestion at most four. In [the assembly](assembly.md), use up to $a$ split vertices per site. Replace $`2n`$ by $`an`$ in the order bound, use $`B=1+\lceil\log_2(a/\tau)\rceil`$ and bound the marked fraction by $`2a\alpha B`$. In (3) use $`\binom l2 a(\tau+(23/24)^k)\lt1/4`$, now with $k$ denoting the walk spacing. All choices remain constants. Each seed with an expanding subgraph still supplies order $`\Theta_a(b)`$ and each physical vertex has at most three anchored occurrences. The charge therefore proves (2) with a constant depending on $a$.

## Even unrestricted repetitions cannot restore constant density at small sides

Assume $`b\to\infty`$ with $`\log b=o(\log h)`$. For arbitrary positive wire projections of the stated kind we obtain

```math
tb/h\to0 .
\qquad (9)
```

Suppose instead that $`tb\ge\rho h`$ on a subsequence for fixed $`\rho\gt0`$. The designated sites have at most $`3h`$ occurrences altogether, so at least three quarters of the copies have at most $`12h/t\le12b/\rho`$ occurrences each. Work with those copies. Since $`b\le 4Cn`$, taking $`a\ge768C/\rho`$ leaves at most $`n/16`$ sites per such copy above the cap. Use only the sites at or below the cap as choices. All points, including those above the cap, remain available to connect a region in the logical test. No vertex or edge is removed from the designated grid.

Use the assembly on the retained sites with $`l=l_a`$. Choose the spacing and part threshold for the pair collision bound with $`2l`$ samples instead of $l$. Make the fraction of sites marked by sparse cuts at most $`1/16`$ by decreasing the expansion constant. At most an eighth of sites are then unavailable as choices. Among $`2l`$ stationary samples the expected number unavailable is at most $`l/4`$. The probability of at least $l$ unavailable samples is at most $`1/4`$, regardless of dependence. Except with probability less than $`1/4`$, no pair of sampled eligible sites shares a part. We again get $l$ eligible sites in disjoint sets of parts from at least half of the starting points. The radius changes to $`(2l-1)k`$. This order of choices avoids requiring a tail estimate that improves with $`l_a`$.

Thus a fixed positive fraction of all copies still furnish expanding models, giving (2) with a constant depending on $`\rho`$. Both factors inside the minimum diverge, a contradiction. This argument gives no rate in (9) uniform in the multiplicities. In particular (2) itself for unrestricted multiplicity remains open.
