# Lower bound for adaptive inspection after reading every relabelled score

Keep **exactly** the starting rank of [the split construction](split.md), including the original $Q$ threshold with $`f=5t^2-4t`$ and $`t=\lceil R^4\rceil`$. We will use additional small matching projections permitted by this one rank.

For a value $v$, work on the promise $`\mathcal C_v`$ that **every** relabelling has old score $v$. After receiving that constant, a decision tree may inspect up to
```math
k_0=\lfloor V/16384000\rfloor=\lfloor M/8000\rfloor
```
distinct vertex names. At each step it may select any new name based on all earlier replies and see the whole induced graph on the names so far. The tree may be nonuniform and arbitrarily large. It may use the full description of the starting rank, the experiment and the target rank. Only the answers received about the current graph are limited. Different constants may use entirely different trees. The tree need only compute the new score on its own promise.

**Theorem.** Fix a degree $`A\ge1`$ bounding the selected rank's projected positive tests by $`N^A`$. The score $s$ must be increasing and integer. There is no further price assumption for this lower bound. Among the $H$ sets of (10), let $b$ count those on which **no** such tree computes $s$. There is a number
```math
D_A=\Omega_A(N/R^2)
```
such that if $`b\lt h_*=\lfloor H/4\rfloor`$, then for each actual coupled pair $`X,Y`$, before averaging over the law of the experiment,
```math
\bar s(X)-\bar s(Y)\ge D_A-b . \qquad (12)
```
The bar takes the uniform orbit mean. In particular to achieve mean loss $`\le(1-\eta)q`$ requires more than the inspection budget on at least $`D_A-(1-\eta)q`$ different old values for all sufficiently large orders. If $`b\ge h_*`$ the count is automatic. The constant can depend on the **fixed** price degree. The starting rank does not depend on it.

Thus even rules with access to the full old orbit vector **and** subsequent adaptive local inspection fail on this witness. In fact all restrictions on the rule outside the indicated sets can be removed, retaining validity of the new rank. This is a lower bound on this mode of obtaining a score. A polynomial circuit can of course inspect many more names.

## Shorter projections within the existing guards

Use the public Cslib Frontier result [`degreeThree_lower_bound`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L94), with [its size and promise conventions](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L51-L106). Compare the [earlier accounting for native lists](https://github.com/amcnamara/research-complexity/blob/4d8bad3df2c8e5c096185c9f2b75cb20eac9f25e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md#external-input-and-accounting). Some constant $`\kappa\gt0`$ and a sequence of subcubic bipartite hosts of side $`n'`$ give lower bound $`2^{\kappa n'}`$ for monotone circuits deciding perfect matching on all subgraphs, including input nodes in the size. We use only the existential statement. Choose
```math
n'=\lceil (A+3)R/\kappa\rceil .
```
Eventually $`2^{\kappa n'}\gt N^A+(n')^2+2`$. The host must admit a perfect matching, or the constant zero test suffices. Delete all edges in no perfect matching. On every subgraph of the original host the function ignores those edges, so the price bound survives after allowing the indicated input and constant nodes. Each retained flag is essential by taking exactly a matching through it and deleting that flag. The new number of flags $`e'`$ lies between $`n'`$ and $`3n'`$.

Adjoin $l$ disjoint four-cycles, using $l$ of [(2)](strip.md#an-interval-with-a-single-polynomial-positive-answer-test). The side and flag counts become
```math
h'=n'+2l,\qquad f'=e'+4l=O_A(R),\qquad f'-h'\ge2l .
```
All flags are still essential. Pinning the added cycles high gives the previous host. Hence no $`N^A`$-gate binary positive test can decide the enlarged matching predicate on all flags, even with arbitrary sharing and free constants. These extra cycles provide spare vertices beyond the marked-count threshold irrespective of how many original edges were deleted.

Use [the selector, leaves, fillers and separate block](selection.md#a-sequence-of-weights-that-cannot-be-made-constant) with $`h',f'`$ in place of $`h,f`$. The marked count is between $`k+f'-h'-1`$ and $`k+f'-h'`$, strictly above $`k+l`$ and below $`k+2f`$ eventually. Thus the old $`Z=P=1,Q=0`$ region works unchanged. Every flag is read once. The varying part of the weight is exactly the flag weight.

Already this substitution improves (7), (10) and (11) by replacing the denominator parameter $f$ in the forced increases by $`f'`$. It requires no change to the earlier examples. For (12) set
```math
D_A=\left\lfloor\frac{H-2h_*}{f'+1}\right\rfloor .
```
Its order follows since $`l=\Theta(R)`$ and $`H=\Theta(N/R)`$. The [earlier board proof](selection.md) remains an alternative input with the smaller rate $`N/R^9`$. The inspection argument below works with either rate.

## Two transcripts can be fixed at once

Call an index good if the tree exists for $`v_i=L_-+\nu'(i)`$, using the offsets in [the spread construction](split.md#spread-the-two-comparable-values-over-two-intervals). Fix one such tree for each good index, completed arbitrarily off the promise within the same query budget. For **any** labelled template graph $U$, let $`g_i(U)`$ be the answer of this tree on $U$. The old vector supplied to the tree is the constant $`v_i`$ even when the template itself has a different old score. We next show that the transcripts being used can always be realized on their promises.

For any two good indices $`i\lt j`$ run the two trees on $U$. Embed the union of their queried names, of size at most $`2k_0`$, in the separate block of the small matching projection. Pin the induced graph on these names to agree with $U$. A spanning cycle avoiding pairs inside the queried set exists since this set has size less than half the block. Alternate the queried vertices with distinct other vertices and insert all remaining ones along the cycle. Present edges in the induced graph and the spanning cycle are compatible.

The baseline can still be set to **any** $`a_0+i`$ used above. To check the constants, the separate block has $`k-o(k)`$ vertices. At most $`\binom{2k_0}{2}\lt0.001 k^2`$ edges there are fixed by the queries. The cycle uses $`O(k)`$ more. With all flags low the minimum is below $`0.51 k^2`$ and the maximum exceeds $`0.99 k^2`$ for large $m$. The required weights range from $`\lfloor0.70k^2\rfloor`$ to that plus $`o(k^2)`$. Take successive prefixes of the remaining edges. The answer on every flag cube is unaffected by these pins.

At all flags low take the graphs with weights $`a_0+i,a_0+j`$ in increasing order. The two old vectors are the required constants. The respected transcripts imply by determinism that the two new scores are $`g_i(U),g_j(U)`$. Therefore $`g_i(U)\le g_j(U)`$.

If $`j=i+f'`$, instead use the **same** pins and take all flags low and all flags high in that one projection. Both transcripts are still respected and the two weights are again exact. If the new scores were equal, monotonicity on the cube would put **every input of the projection** at a single new level. Its test would violate the matching bound. Therefore $`g_i(U)\lt g_j(U)`$. This argument needs only the two corner transcripts, even if the intermediate values have no tree at all.

Choose good $`i_-`$ among the first $`h_*`$ and $`i_+`$ among the last $`h_*`$ when $`b\lt h_*`$. Pack the $`D_A`$ disjoint blocks as in (10). At most $b$ blocks have an endpoint without a tree. Across the others use strict increase, and between them use the order for arbitrary good indices. We have proved on every template
```math
g_{i_+}(U)-g_{i_-}(U)\ge D_A-b . \qquad (13)
```
The auxiliary graph may change with the two indices. The value $`g_i(U)`$ is fixed by the same tree and template whenever index $i$ recurs.

## Respecting the observations at the real endpoints

For any labelling $U$ of an initial yes graph run the tree at $`i_-`$ on $U$. Leave **all pairs within its queried names unchanged**. Fill the unprogrammed data high elsewhere as in $`Y^+`$. Relative to the full fill, at most $`\delta\le\binom{k_0}{2}`$ high bits are missing, where $`\delta`$ denotes the actual deficit. Add $`\delta+i_-`$ edges among unqueried isolates while keeping one vertex isolated. This fits since $`V-W\ge500M`$ eventually, $`k_0\le M/8000`$ and $`h_*=o(M^2)`$. The resulting graph is above $U$ at weight $`\beta+i_-`$, has $`B'=0`$ and its old vector is the required constant. By monotonicity,
```math
s(U)\le g_{i_-}(U).
```

For any labelling $U$ of a terminal no graph run the tree at $`i_+`$ instead. Retain $`q(a+1)`$ high programmed bits as in $`X^-`$, and also retain every other high data bit within the queried names. Call the extra number $`\delta\le\binom{k_0}{2}`$. Write $`i_+=H-h_*+j`$ with $`0\le j\lt h_*`$. Delete $`\delta+h_*-1-j`$ edges between unqueried selectors and a fixed set of $M$ fillers. At least $`(M-k_0)M`$ choices are available and no selector loses more than $M$ such edges. No observed pair is changed. The result lies below $U$ at weight $`\alpha-h_*+1+j`$ with $`B'=1`$. Hence
```math
s(U)\ge g_{i_+}(U).
```
Both assertions use [the extended mask](split.md#let-the-data-mask-tolerate-two-changes-outside-the-array) and preserve $`Q=1,Z=0`$ under every relabelling.

## Returning to the actual law

For each good index the transcript distribution on uniform labellings agrees on the two coupled graphs. Indeed expose the chosen names sequentially. Conditional on the previously assigned vertices, the next actual vertex at a new name is uniform among unused vertices. Use the winning bijection in [the game](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/controls.md) to couple these choices, retaining the previous pebbles. This supplies exactly the required uniform marginals and all observed edges agree. The argument is valid for adaptive choices since the two histories agree. No common transcript across all indices is needed.

In particular $`\bar g_{i_-}(X)=\bar g_{i_-}(Y)`$. Average (13) on relabellings of $X$ and apply the two deterministic endpoint bounds. This gives (12), with neither a new law for the interior of a batch nor a change of the joint array law. Even the expectation over the coupled pair itself has not yet been taken. The new conclusion concerns orbit means. Arbitrary unrelated individual labellings may give different transcript values.

**Weight adjustment.** If the trees compute $`s(x)-v(|x|)`$ on the indicated sets for a common increasing real $v$, use their answers plus $`v(a_0+i)`$ as $`g_i`$. The two corners still give integer scores. The endpoint comparisons lose at most $`v(N)-v(0)`$ in total as in [(11)](comparison.md#a-concrete-optimal-coarsening-and-a-weight-correction), since the auxiliary and the endpoint weight intervals are disjoint in order. Thus an additive correction of range $`o(N/R^2)`$ does not repair (12) with $`b=o(N/R^2)`$. An arbitrary additional dependence on the weight is outside this bound.
