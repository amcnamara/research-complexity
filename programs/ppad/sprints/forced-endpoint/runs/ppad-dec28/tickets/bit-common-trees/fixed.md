# Fixed wiring and adaptive choice of the tree

**Candidate for sharing.** In the [printed-bit model](matching.md), fixing all the wiring in advance still allows a promised family of rank $`2^{\Omega(N/\log N)}`$ on every binary tree at $K=2$. On this family an ordinary Boolean formula of linear size in the vertex length suffices.

More generally, let a deterministic representation see the wiring, then obtain $t$ adaptive answers, each an XOR of arbitrary Boolean functions of **individual records**. It may choose a different tree and tensors at every transcript. It need only be correct at that leaf on promised inputs following that transcript. For each positive multiple $r$ of twelve there is a fixed wiring of vertex length $`r+2\le m\le49r+2`$ where some leaf requires

```math
\log_2 D + 2t \ \ge\ r/12.
```

Here $D$ is the largest bond at that leaf, or the largest sum of bond dimensions at an edge for terms on one common tree there. The leaf still takes the original printed bits, once each, with arbitrary ordering. There is no shared-tree requirement **between** transcripts. We grant the entire control structure, its local feature tables and the choice of tensors for free, counting only worst-case answer depth and the indicated width. In particular the bound includes adaptive raw-bit inspection. It does not grant a new input coordinate holding a joint function of several records.

**Lengths.** A coordinate with both outputs zero and ignored everywhere else embeds an old graph at extra bit zero and isolates the other half. Reprint all names at the new width. This extends the [even-length lower bound](matching.md#model-and-bound) to odd vertex lengths by taking the preceding even length. The parity upper construction works unchanged. For the fixed-wiring bound at any large prescribed $m$, take the largest multiple of twelve with # Fixed wiring and adaptive choice of the tree

**Candidate for sharing.** In the [printed-bit model](matching.md), fixing all the wiring in advance still allows a promised family of rank $`2^{\Omega(N/\log N)}`$ on every binary tree at $K=2$. On this family an ordinary Boolean formula of linear size in the vertex length suffices.

More generally, let a deterministic representation see the wiring, then obtain $t$ adaptive answers, each an XOR of arbitrary Boolean functions of **individual records**. It may choose a different tree and tensors at every transcript. It need only be correct at that leaf on promised inputs following that transcript. For each positive multiple $r$ of twelve there is a fixed wiring of vertex length $`r+2\le m\le49r+2`$ where some leaf requires

```math
\log_2 D + 2t \ \ge\ r/12.
```

Here $D$ is the largest bond at that leaf, or the largest sum of bond dimensions at an edge for terms on one common tree there. The leaf still takes the original printed bits, once each, with arbitrary ordering. There is no shared-tree requirement **between** transcripts. We grant the entire control structure, its local feature tables and the choice of tensors for free, counting only worst-case answer depth and the indicated width. In particular the bound includes adaptive raw-bit inspection. It does not grant a new input coordinate holding a joint function of several records.

49r+2\le m`$ and pad the graph below to length $m$. The extra records are constant and the free positions remain separate.

## A family with every assignment promised

Use a simple graph $H$ on $r$ sites with $b$ edges. In addition to the [two tag bits](matching.md#how-one-matching-enters-the-promise), take data, check and feedback registers $`(u,c,h)`$ of lengths $`r,b,b`$, so $`m=2+r+2b`$. Keep the same tag maps. Give successor data output $i$ the table $`(0,x_i,1,0)`$ on the two tags. The successor checks are zero, and feedback output $e$ is $`c_e\land\neg h_e`$. The predecessor payload is

```math
(0,G(u),h),\qquad G_e(u)=g_e(u_i,u_j)\quad(e=ij),\qquad g_e(0,0)=0.
```

The pairs $`i,j`$ are fixed input names. Use ignored names as needed for the fixed two-input format. The independent free positions are exactly one truth bit per data site and the last three truth bits per test. Thus this is a subcube of the **raw** print. Its wiring is constant across both promised colours.

For fixed $H$, writing the template and inserting these bits uses $`O(N)`$ bit writes. On this face a formula can test every edge with a constant number of binary gates using its two data bits and three truth bits, then conjoin the negated tests. This costs $`O(r+b)`$ even with duplication of leaves. Construction of the sparse graphs below is existential and the displayed formula is nonuniform.

To verify the answer, from either possible mutual tag transition the tail must have $`u=0`$, $`c=G(d)`$ and $`h_e=c_e\land\neg h_e`$, where $d$ is the proposed successor data. The last condition holds exactly for $`c=h=0`$. At tag 00 we have $`d=0`$, so there is just the source edge to the blank tag-01 vertex $a$. The source has predecessor itself. At tag 01 we have $`d=x`$, so the only possible extra edge starts at that same $a$ and ends at $`(10,x,0,0)`$. It exists exactly when $`G(x)=0`$. All other vertices are isolated. The unique other endpoint therefore has bit $`[G(x)=0]`$ on the whole subcube.

## A matching after choosing the topology

Use the [sparse graph argument from cr-switch](../../../../../../../representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-switch/gap.md#a-family-with-many-distinct-partial-sums-on-every-tree) at `b83b72bda1ed9b3e36eb3ee03a75dbde9d2e0f6c`. Join each vertex to its image under each of 24 independent random permutations, ignoring loops and duplicate edges. Then $`b\le24r`$ and the maximum degree is at most 48. For two disjoint sets of $`r/4`$ vertices each, the chance that no permutation sends a point of the first set into the second is at most $`(3/4)^{6r}\le e^{-3r/2}`$ by sampling without replacement. There are at most $`3^r`$ ordered pairs of sets. Fix a graph with an edge between every such pair. Every split with at least $`r/3`$ sites on both sides has a crossing matching of size $`k\ge r/12`$. A smaller maximal matching would leave at least a quarter unmatched on each side.

Mark only the $r$ successor data positions. Every tree has such a split by [marked tree balance](Cut.lean). In the absence of preprocessing use XOR tests on a crossing matching and zero tests everywhere else. Pin the unmatched data to zero. This again gives a fully promised identity matrix of size $`2^k`$. The geometry of the graph on strings remains a single path and isolated vertices throughout.

## Keeping the matrix inside one adaptive transcript

Use $`g_e(a,b)=z_e(a\oplus b)`$. This specialization repeats $`z_e`$ in two positions **of the same record**. We will pin both to constants before taking the minor. Every record now varies with at most one binary parameter, so even a nonlinear Boolean test of one record is affine in that parameter.

Follow the transcript at $`x=z=0`$ and take the tree there. Find the marked cut and matching as above. Pin all data and mask bits outside the matching to zero. Write $u,v$ for the remaining data on opposite sides in matched order and $z$ for the remaining mask. Replaying the same transcript is equivalent to

```math
Au+Bv+Cz=0
```

over $`\mathbb F_2`$, with at most $t$ rows. Each query on this path is fixed by earlier answers. Subtracting its answer at the origin removes its constant term, and meeting every equation suffices by induction. Query choices on other paths do not enter.

**Affine square lemma.** Choose a maximum-weight $z$ for which $`Cz+(A+B)w=0`$ for some $w$. At least the zero pair is feasible. Split any $k$-bit vector $y$ into $p$ supported on the ones of $z$ and $q$ supported on its zeros, with $`y=p+q`$. Let $U$ be the kernel of the linear map

```math
y\longmapsto\big(Cq+(A+B)p,\ Ap\big).
```

Then $`\dim U\ge k-2t`$. For $`y\in U`$, the pair $`(z+q,w+p)`$ is feasible. Maximal weight forces $`q=0`$ because its support is disjoint from that of $z$. Consequently $`Ay=By=0`$ and $y$ is supported on the active coordinates.

Pin the chosen mask wherever its truth bits fall. Take rows $`w+y`$ and columns $`w+y'`$ independently for $`y,y'\in U`$. All entries follow the same transcript. Equality at active sites holds exactly for $`y=y'`$. The rank at that edge is at least $`2^{\max(0,k-2t)}`$, proving the claim. Even a leaf allowed to fill in every other transcript arbitrarily must pay this cost.

The loss is sharp for this **pinned-mask rectangle step**. If $`k\ge2t`$, impose $`u_i=v_{t+i}`$ for $`1\le i\le t`$. Any nonempty rectangle inside the transcript fixes both of those bits for each $i$. With the mask pinned, these $2t$ pairs contribute only one-sided factors. The remaining $`k-2t`$ pairs attain the bound with all tests active and the forced bits fixed to zero. This does not establish optimality over all matchings or all transcripts.

## A consequence without a common tree

Use the same fixed graph and put $`g_e(a,b)=a\land b`$ on every edge. Then only the $r$ data positions vary and the answer says that their ones form an independent set. Complementing the variables gives the positive graph CNF. The following application uses the graph-CNF argument of [Bova, Capelli, Mengel and Slivovsky, v3 of 19 February 2015, Theorems 3 and 4](https://arxiv.org/pdf/1411.1995v3#page=9). We give the counting details for the balanced matching property used here.

Any Boolean decomposable negation normal form (DNNF) for any completion restricts by constants to one for this function. Negations are at inputs, AND children use disjoint variable sets, and OR gates may overlap. Size counts gates and wires, with sharing allowed. If its size is $s$, binarize, add any missing variables at the root by tautologies, and make OR children mention the same variables by conjoining tautologies for missing sites. The resulting size is $`O(r(s+1))`$ and decomposability is preserved.

Each satisfying assignment traces a computation taking one true child at OR and both at AND. Follow OR choices and larger AND children until the support first drops to at most $`2r/3`$. It still has at least $`r/3`$ sites. Each such gate supplies one rectangle under its own split. Take all its satisfying assignments inside, and all assignments outside extendable to an accepting trace through that gate. They combine freely because every AND sibling on a witnessing path is disjoint from the gate. These rectangles cover all independent sets.

Each crossing edge of a matching forces one of its ends to be zero throughout a nonempty rectangle, else combining a row and column violates it. This forces at least $`r/12`$ distinct zeros. For a uniform independent set, conditioning on earlier forced zeros deletes those vertices. In the remaining graph at most $`2^{48}`$ sets avoiding a given vertex map to any one containing it by erasing its neighbours and inserting it. Thus each next zero has conditional probability at most $`2^{48}/(1+2^{48})`$. It follows that

```math
O(r(s+1))\ \ge\ (1+2^{-48})^{r/12}.
```

This yields an exponential lower bound even without a prescribed decomposition tree in the **Boolean DNNF** model. The rectangle argument uses acceptance by a union. It does not apply to sums with cancellation on different trees.

## Failed tests and scope

* Disabling a test only in the feedback equation fails. With one failed XOR test, setting successor feedback to zero while retaining that predecessor check makes a nonblank tag-01 tail mutual. The source path stops at blue $a$ while a different blue source points to a red sink. The actual construction disables the predecessor check.
* For an AND graph with an edge on the first two sites, send spare tag 11 to itself under both tag maps. On that tag set successor data to the unit word at the first site. The same feedback argument gives exactly one extra edge from the blank tag-11 vertex to a distinct red vertex. Passing the original tests now gives three red answers. When the first two data bits are one, the result is mixed for **every** assignment to the other sites. Crossing parity is zero there. Another legal completion can replace just that mixed subcube with equality on two halves of the remaining data, of rank $`2^{(r-2)/2}`$ on their split. No such change touches the promised minor.
* Appending [the cycle control](../../../../../../CONTROL.md#cases-every-proposed-transfer-must-survive) adds one vertex bit. Tag zero retains the maps and tag one flips the colour and copies everything else. Each output may now read the extra tag and its own bit in addition to its original inputs, so locality at most four suffices. The print has $`2(m+1)(4\lceil\log_2(m+1)\rceil+16)`$ bits in a four-name format. The $`2^{m-1}`$ two-cycles add no endpoints. This is a check on the observable, with changed input coordinates.
* If preprocessing may supply even one uncharged joint feature computed by the linear-size formula on this face, its value alone suffices there. Neither a sum of record-local questions nor a low-bond leaf automatically captures unrestricted preprocessing. A transfer for the full problem still needs a bound taking every full-domain separator of size $s$ to, for example, $`t+\log D=O(\log(s+N))`$. A polynomial bound on $t$ alone is insufficient.

## Evidence

The first estimate for adaptive preinspection lost $3t$ in the exponent by treating masks and the two sides separately. Allowing a common offset $w$ in the maximality argument saves $t$. [Transcript.lean](Transcript.lean) proves the affine square including its cardinality and diagonal criterion over a finite field. [Fixed.lean](Fixed.lean) proves the exact list of edges for every check map sending zero to zero. Use the toolchain and environment in [the matching replay](matching.md#comparisons-and-verification).

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Fixed.lean")
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Transcript.lean")
python3 -B "$ticket/fixed.py"
```

Only `propext`, `Classical.choice` and `Quot.sound` appeared across the axiom reports. [The finite checks](fixed.py) passed 208 base descriptions, the deliberately broken test, extra red path, two mixed completions and cycle padding. They checked the square for all 4,680 matrices at $`(k,t)=(1,1),(2,1),(3,1),(2,2)`$ and 120 seeded larger cases. The graph choice, reduction from adaptive transcripts, use of the square at a tree edge, and DNNF proof are hand deductions. No independent check is claimed.

**Attribution coverage.** Compared the [matching sources](matching.md#comparisons-and-verification), the earlier sparse construction and the graph-CNF proof. The indexed program and history searches included common trees, matching flattenings, shifted equality and affine restrictions, with semantic search on matching tensors. The local history shard warned of staleness. The academic index covered arXiv updates through 25 December 2026, S2AG CS of 10 November 2026 and Crossref-to-arXiv of July 2026. Citation and reference probes used arXiv 2612.13413, 1411.1995 and quant-ph/0608060, and the Van den Nest journal and Itsykson conference and journal DOIs. The conference DOI was absent, the recent exact-search record lacked useful citation coverage and earlier references are sparse. Web comparisons included shifted equality, graph CNFs and parity decision trees. The ECCC report provides the equality locator, with no theorem numbering assumed across editions. No claim of priority for the method or this combination.
