# A simultaneous receiver using the raw weight

**WINDOW · circuit · candidate.** A growing window works on a strict subpromise of the actual residual. The additional assumption concerns the number of vertices where the four slope bits and one parity bit cannot vary independently after filtering. Their locations are unknown. The construction uses the same raw selector for the reviewed pair, the new observations and the decision. It covers the [adverse inputs for supported entries](residual.md). A linear set of independent choices in the prescribed fillers proves a limitation of the construction on the full residual.

## Promise and target

Keep the [fixed experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison), including the exact labelled split graph at each sufficiently large order $v$, trees, requests, fillers, matching, first-core singleton charge and $`P=16v`$ physical ports. Use deterministic nonuniform circuits with zero error. Pay once per binary AND, OR and unary NOT, including input complements and shared producers. Wires, constants, depth and reuse are free. Write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$.

Take $U$ to be the entire upward closure of coherent address rows and $V$ the entire downward closure of common two-entry table columns. Use the actual [reviewed pair](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) of [the fixed-scale construction](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#two-outputs-for-the-whole-list). The bit $`F_+`$ conjoins the free-boundary tests. The bit $`F_-`$ asks for every vertex to have an individual response somewhere. Write

```math
Z=\{x:(F_-(x),F_+(x))=(0,1)\}.
```

There is no membership bit or layout input. On all of $U$ the first test $`F_+`$ passes and on all of $V$ the response test $`F_-`$ fails. A raw decision $G$ on $`U\cap Z,V\cap Z`$ would therefore give the full decision $`F_-\lor(F_+\land G)`$. The [joint price](#price-before-and-after-sharing) matters at the literal cap.

### Which extra negatives are decided?

At each vertex a label is a vector $`(s_1,s_2,s_3,s_4,p)`$ of five bits. Fix any public binary address shift $\tau$ on edges. A legal label satisfies

```math
 s\cdot(a+\tau|_u)=p\quad\text{for every enabled star }a\text{ at }u .
```

A witness assigns legal labels agreeing in the two copies of every edge slope and with odd total of the $p$ bits. Such a witness excludes $U$ by cancellation on a coherent assignment. It is equivalent to membership in $V$ before restricting labels. Indeed translate back the right sides, which preserves total parity, and realize their difference from the original singleton charge as sums of common edge offsets by solving on a spanning tree. The converse uses the two table entries as offset and offset plus slope. This applies also to subsets of columns.

One trial supplies, at each vertex $u$, a sublist $`A_u(x)`$ of legal labels. Take it antitone in the enabled ports, depending on a constant number of stars. A fixed restriction on slopes followed by the legality test suffices. More generally, each raw port may occur in the designated inputs of at most $b$ local lists per trial for a fixed constant $`b\ge1`$. Each trial has its own fixed rules and shift. Call a list **product** if it equals the Cartesian product of its five one-bit projections. Include empty lists as product. Let $`d(x)`$ count the other vertices.

Take $`1\le w\le\lfloor\ell/32\rfloor`$, with $b$ fixed. For the numeric price below use $`b=1`$, or replace the maximum width by $`\lfloor\ell/(32b)\rfloor`$. For any predetermined $T$ trials, one receiver accepts **all** $U$ and rejects every element of

```math
 (V\setminus Z)\ \cup\space
 \{x\in V\cap Z:\text{ some trial retains an odd witness and }d(x)\le bw\}. \qquad (1)
```

This is a pointwise guarantee on the original words. No further closure of the second set is asserted. A single trial can retain exponentially many witnesses and have linearly many ambiguous sites.

## A positive guard for the changing lists

A trial need not reveal the exceptional sites or even their exact number. For raw word $x$ use

```math
 S(x)=b|x|+d(x).
```

Every added permission can reduce the second term by at most $b$. For a physical implementation, give each site the sum of the raw bits on which its list depends plus its nonproduct indicator. This local integer is increasing, since the indicator drops by at most one. Enumerate its unary thresholds by fixed monotone truth tables. Add enough copies of each raw bit to give it total multiplicity $b$. The sum is exactly $S$, so all thresholds cost $`O(P^2)`$ gates by successively inserting unary bits. This also works for arbitrary fixed Boolean local rules for detecting exceptions when they use the same bounded sets of ports. The indicator itself need never be exposed.

In the raw interval $`a\le |x|\le a+w-1`$, accept this trial immediately if $`S(x)\ge b(a+2w)`$. This cannot happen when $`d(x)\le bw`$. If the guard is low, then $`d(x)\lt 2bw`$. It remains to compute an increasing decision that is exact for absence of a retained odd witness when there are at most $`r=2bw`$ exceptional sites. Underestimation of the count in this step would be unsafe.

## Check all the exceptional interactions together

First work positively in **label availability**, a decreasing observation of the raw input. Use

```math
 J=\left\lceil 2^{5r}\big(1+r\ln(v+1)\big)\right\rceil
```

fixed two-colorings. Each set of at most $r$ vertices is green with every neighbor outside it red in some coloring. Independent fair colors succeed with probability at least $`2^{-5r}`$ by degree four. There are at most $`(v+1)^r`$ candidate sets by padding lists, giving existence by a union bound. Nothing is sampled in the circuit. Partition into green connected components of size at most $r$ and singletons for everything else.

For each partition take the following relaxation.

1. At each edge require both endpoints to choose bits available at the other end, testing the original opposite list by OR. For an internal edge of a part also require the chosen bits equal.
2. Enumerate the choices in each part, one available label at each vertex, subject to these conditions. Output both flags for possible total contribution parity within the part.
3. Fold the possible parities across parts by the four binary products and two ORs for each pair of flags. Test odd. AND this result over the $J$ partitions.

A global odd witness passes every relaxation. Conversely, take a coloring isolating the exceptional sites. Each edge with two exceptional endpoints lies inside one part. Combine choices giving odd total. On an edge between two exceptional sites retain the common slope. At any other edge keep the exceptional end's bit if present, and otherwise one arbitrarily designated end's bit. Each new value is allowed at both ends by the opposite-list test. A product list can reassemble all its incident bits keeping its own contribution unchanged. Thus the resulting labels are admissible with odd total. Empty lists prevent even the relaxation from passing.

This parallel calculation is exact whenever $`d(x)\le r`$. Dualize the entire circuit by swapping AND and OR and constants, starting from increasing label **absence** flags computed by local enumeration. This gives the complement of the relaxation without a single physical NOT. OR that complement with the positive guard. If an input is in $U$, the guard passes or the relaxation is exact and no odd witness exists. If it has the indicated witness and $`d(x)\le bw`$, the guard is low and every partition passes the relaxation. Thus AND over trials gives the required $G$ for (1).

This is an application of [Cai, Chan and Chan, Section 2](https://www.cse.cuhk.edu.hk/~lcai/papers/rndspr.pdf#page=4). The [reference construction](https://github.com/amcnamara/research-complexity/blob/86b728bfb1d5456ef87f3891cf6f8c67b5645294/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-width-transfer/placement.md#general-positive-gate-construction) uses a related separation family to find a compatible change from given defaults. Here every partition gives a necessary condition on a dual witness. One partition suffices for the converse because independent coordinates at the other endpoints can be changed while retaining their contribution bits.

## Price before and after sharing

Use $`w=\lfloor\ell^\theta/(32b)\rfloor`$ for $`0\lt\theta\le 1`$ and large orders. One part of size $t$ takes $`O(t32^t)`$ gates, including all local choices. All partitions together need at most $`O(P\,2^{10r}(1+r\ln(P+1)))=o(P^2)`$ per trial since $`r\le\ell/16`$. Add $`O(P^2)`$ for all thresholds of $S$ and $`O(P)`$ for local tests and routing per trial. Thresholds outside the range are constants. These are bounds on the physical positive gates.

The pair uses raw bins of length $`w_0=\lfloor c\ell\rfloor`$ at its reviewed fixed scale. Refine the two raw grids by taking the union of their endpoints. There are $`M=O(P/w)`$ resulting cells, each feeding its two original bins. The union is fixed once. Select amongst these cells with the [reviewed selector](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md), using thresholds of the raw count at the appropriate boundaries. Write $`k=\lceil\log_2 M\rceil`$. With padding to a power of two, the selector uses $`4(2^k-1)`$ gates including all $k$ NOTs. Route the coarse indicators by OR. The costs below include the selector, one $`O(P^2)`$ raw count, and the two final binary gates.

* Separate selectors would cost $`\lceil\log_2(1+\lfloor P/w_0\rfloor)\rceil+\lceil\log_2(1+\lfloor P/w\rfloor)\rceil`$ NOTs. With one selector but separate copies per refined cell, an upper estimate is $`O(M(P^{7/2}+TP^2))`$ total.
* Share the reviewed positive network, the trials' partition tests and each count across **all** cells. For each trial OR its threshold wires gated by raw-bin flags, so there are only $`O(M)`$ further gates per trial. The exact pair and the new decision together need

```math
 O(P^{7/2}+TP^2)\ \text{total gates},\qquad
 k=\ell-\theta L+O(1)\ \text{NOTs}. \qquad (2)
```

In particular for $`T=P^2`$ the separate-copy estimate is $`O(P^5/\ell^\theta)`$ and the shared estimate is $`O(P^4)`$. For $`T\le P`$ even the literal $`P^4`$ cap suffices eventually. For $`T\le P^6/\ell`$ the joint estimate is $`o(P^8/L)`$. Taking first $`\theta=1/2`$ and then $`\theta=1`$ gives the two target savings on (1) at the same fixed exponent on **all sufficiently large orders**. The logarithmic choice permits at least as many exceptional sites. A constant subdivision of a width of $`\sqrt{\ell}`$ or $\ell$ is included in the additive NOT constant.

Under the three [lower premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), the reviewed projected-input lower bound applies to (1) at $`P^8`$, since (1) retains the direct negative closure and all positives. Thus $`\ell-L+O(1)`$ is sharp for this **combined restricted** promise. This lower inference does not apply to the residual alone.

### Using off-index redesign

The receiver can take raw data through off-index coefficients as in [the shortest substitution](https://github.com/amcnamara/research-complexity/blob/5a49f6d49b7c0f5881a795c62f1bcb1cd51c67fb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-off-index/transport.md#the-shortest-reduction). Here is the adaptation to a raw-weight selector. Use the [coarsening](support.md#the-exact-premise), liveness and one extra NOT for zero versus positive sum of group dimensions. For each port bit $z$ choose two distinct singleton masks outside its group from three fixed singletons. In each use $`z\land[E\ge1]`$ as an off-diagonal coefficient at exterior index zero. The matched coefficient is zero because all active variables are pinned in the reduced coefficient space. At positive total dimension the OR of these two observations equals $z$. Feed these exact bits to the positive computation with the original selector flags. For zero dimension and live lists, require all single-edge compatibility tests on group boundaries. The lists are singletons, so this is exact. Reject nonlive words. At most $`O(P^2)`$ further gates suffice even with separate zero-index arrays per port, since the matched exterior consists of points. This variant returns the decision. Keep the raw reviewed pair in parallel on the common flags if its two original bits are also required everywhere. The extra NOT does not affect (2). The off-diagonal wire fails support whenever high. No support assumption is used by the constructive receiver.

## Why one-site trials cannot finish the full decision

Suppose every trial's retained labels at a vertex depend only on that vertex's raw star, antitonically. This includes arbitrary fixed lists of permitted labels, without an affine restriction. Allow any polynomial number of such trials and arbitrary fixed shifts, even separately per interval. The following limitation applies to the actual guard and partition receiver above.

Use the linearly many isolated fillers before request matching in the [fixed order completion](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge). There are at least $`(v/2-32)/5`$ such fillers, each adjacent to four distinct core vertices. Use slope one on every edge away from them. At each such filler independently choose all four adjacent slopes zero or the first two one and the others zero. Use zero offsets and the original charge. These are full negative columns.

The used edges form one connected graph containing the core, as every nonisolated guest or filler vertex has a core request. It has linear order. Every tested region of the pair omits a used vertex for sufficiently large orders. Solve the parity equations with just that omitted vertex defective by a spanning tree. This supplies every free-boundary test. Thus every column belongs to $`V\cap Z`$.

The only odd slope witness before filtering is the column's own slope choice. At a full list the only slope is zero. At a proper hyperplane the labels correspond to zero and its defining equation. Connectivity forces the whole used component if any nonzero slope occurs. At a given filler a trial can simultaneously retain this witness's local label **and** have a product list in at most one of its two states. Retaining zero on the full list forces retention of zero on the smaller one by antitonicity. Keeping the actual nonzero label there too gives exactly two labels differing in at least two coordinates, which is not a product. The assertion is independent of shift.

For $f$ isolated fillers the number of columns where a given trial retains the witness and has fewer than $`2bw`$ exceptional sites is at most $`\sum_{i\le 2bw}\binom fi2^i=2^{o(f)}`$. Outside this union over all trials, every trial either passes its acceptance guard or has no retained odd witness and is exact when the guard is low. Thus the receiver accepts some residual negatives on **every** sufficiently large order. The promise for (1) is genuinely smaller. These particular columns have only full lists and hyperplanes and can be handled by the [reviewed dense-row method](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-edits/tests.md#a-bob-row-after-up-to-three-deletions). This counting argument does not apply to filters using neighboring information.

### Implication for the full receiver

By the upper calculation a family of bounded-overlap trials of the priced size covering every $`V\cap Z`$ would imply the corresponding full endpoint in (2). The first failed premise for the single-site version is coverage, even with free choice of the shifts. The [common count obstruction](range.md) also excludes full coverage after bounded-overlap rules on a shared linear-length monotone supply. Its [extension](fallback.md) accounts for an additional rejection branch. More generally any raw residual circuit with $u$ binary gates and $`k\le\ell-\theta L+O(1)`$ NOTs fits the [reviewed replay bound](https://github.com/amcnamara/research-complexity/blob/370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md) when $`u+k=o(P^8/L)`$. With $`h=\max(k,\lceil\log_2(1+\lfloor P/w_0\rfloor)\rceil)`$ this costs $`h+3`$ NOTs and $`(2\lceil\log_2(h+1)\rceil+3)u+O(P^{7/2})`$ total gates. A fixed degree without this slack gives polynomial size at a possibly higher degree. The implication preserves an all-orders guarantee or the supplied subsequence. Neither unrestricted gain is proved here.

See [the adaptive lower comparison](residual.md) and [replay and source notes](checks.md).

## Sharing one slope on many edges

Here is a priced way to escape [the trial obstruction](packing.md) on its repeated trees. Use any fixed partition of the edges into classes per trial, prescribing a common slope variable on the whole class. A site now names each incident variable **once** together with its contribution. Expand repeated positions locally when testing legality. Keep the same bounded-dependence, bounded-overlap and antitone requirements on these local lists. Require a fixed set of sites outside which the lists in these new coordinates are always product. Each variable may meet arbitrarily many sites but at most two in the fixed set. The exception count uses these new coordinates **before** any intersections. The earlier receiver is the special case of one variable per edge with all sites in the fixed set.

For each variable intersect the marginal sets of allowed bits over **all** its occurrences. Use these two availability flags in place of the opposite-list tests at each occurrence. Join its two designated sites if it has two, with one edge carrying this variable. The resulting graph has degree at most four, even counting parallel edges. Run exactly the [partition construction](#check-all-the-exceptional-interactions-together) on this graph, requiring equality on internal edges of parts. Include all other sites as singletons. Every genuine retained witness passes. If a coloring isolates the exceptional sites, every variable meeting two exceptional sites has equal chosen values there. Assign each variable the chosen exceptional value if present and otherwise any value in the intersection, which is nonempty because some site chose a value for this variable. The product sites can all reassemble their choices without changing their individual contributions. Expanding equal positions gives a genuine physical witness.

All intersections together take $`O(P)`$ binary gates since each incidence occurs at most once. The number of labels and the maximum degree have not increased. The guard still uses only local lists. Thus dualizing and sharing the result gives the **same** price (2), including both target widths and the off-index option, with the enlarged interpretation of (1).

On any fixed placement of the [long and short trees](packing.md#two-tree-sizes) without a permission block, give each tree including its contact a single variable. Fix every main internal slope to one and every other unused slope to zero. Use zero shift. Fix each contribution to the specified demand there. Retain exactly the locally legal choices subject to these restrictions, on **all** words. Every site has at most one unfixed coordinate, so take the designated set empty. The intersections impose precisely the indicated contact slopes at activated sites and allow both at stars. The total is odd. This one trial rejects every ternary setting on the placement, including arbitrary simultaneous activations. The same works with the isolated filler padding, using zero slopes there. No locations need to be supplied on the input. A different placement can need a different trial. No polynomial list covering all placements or the large attached permission block follows.

The first broken step of the packing proof is the repeated pair of **distinct** coordinates. Two tied physical slopes may now be the very same variable. The [finite two-path test](checks.md#shared-counts-and-additional-rejection) checks the underlying slope sets directly. The general contraction and size bound are hand arguments.
