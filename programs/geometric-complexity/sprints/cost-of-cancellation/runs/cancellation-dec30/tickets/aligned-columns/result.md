# How many independent cancellations does a cheap signed graph need?

**BRIDGE · signed obligation · author candidate.** On the independent orders, one matrix per physical maximum records its contributions between different right columns. The matrices sum to zero. **If their span has dimension $`O(D)`$, the graph needs $`\Omega(D^{3/2})`$ maxima.** At counting cost, the signs on **every** basis of these matrices must encode almost all of a grid of independent order positions. On the repeated orders, keeping at most one slot of each comparison exposes nearly cubic off-column rank in almost every trial, even when a dense right basis is chosen last. No unconditional gain above the counting scale follows yet.

## Model and priced result

Let $`D=n(n+1)/2`$. Take one deterministic acyclic scalar graph returning the support of the hull of binary singles and their pair products on **all** real prices, up to finite uniform absolute error. Count its $`G`$ physical binary maxima once each. Allow arbitrary real affine operations, biases, direct inputs, depth, signed reuse and redesign. The homogeneous limit along rays is exact with those labels. Use genuine incident open continuations to the required tied vertices there. The backward responses may vary, even at equal gradients. No rank restriction is put on the raw rows or the cuts.

Take $`t,p,q`$ proportional to $`n`$ and $`a=tp`$. At each of $`t`$ selectors put each of $`p`$ left labels in one of the $`q+1`$ positions relative to the right labels in fixed order. For the literal input and output columns, [the two residuals (2)–(3)](groups.md) of a gate contribute two rank-one products or zeros. In the joint matrix indexed by column and order on each side, sum the two products and zero its matched blocks. Call this $`O_g`$. Put $`b=\dim\mathop{\mathrm{span}}\nolimits\{O_g\}`$. This dimension measures relations among gate contributions, even when each individual matrix has high rank.

For any basis of $`b`$ gate labels let $`h`$ be the joint entropy in bits of their signs, allowing ties, on the uniform grid. [The work inequality (23)–(27)](fibers.md) gives

```math
 8(G-b)\ge a\big((q+1)2^{-h/a}-1\big),\qquad h\le b\log_2 3 .
```

* At $`G=O(D\log D)`$ this forces $`h\ge a(\log_2(q+1)-\log_2\log_2 q-O(1))`$. The entire grid contains $`a\log_2(q+1)`$ bits.
* If $`2^{h/a}=o(n/\log n)`$ then $`G=\omega(D\log D)`$. A polylogarithmic value gives $`G=\Omega(D^{3/2}/\mathrm{polylog}\,D)`$. The same conclusions hold with $`3^{b/a}`$ in place of $`2^{h/a}`$.
* The proof needs only that orders with equal recorded signs have **no** remaining off-column entries at individual gates. Spanning is sufficient, as is covering the supports. Corrections can be dense. More generally [the group charge (4)](groups.md#the-group-inequality) allows overlaps and partial cancellation. If off-column terms cancel within groups of a partition, bounded group size averaged over physical gates suffices for cubic cost. [Equation (23)](fibers.md#from-one-record-to-a-work-inequality) allows a different partition on each record, and charges its expected cost and the information revealed.

The key step is to restrict **both** orders to one value of the signs. All basis terms then disappear, even at matched columns. The off-column entries vanish gate by gate on this restriction. Each remaining slot can serve at most one column there. For any subset $`F`$ of the grid the sum of the logarithms of the numbers of different column readings is at least $`a(|F|^{1/a}-1)/4`$. Consecutive interval boxes show the dependence on $`|F|`$ is sharp within four. Counting the surviving slots on each such subset and averaging yields the claim. It concerns physical work on any graph satisfying the stated parameter bound. There is no need to infer a common list of backward vectors.

## After a dense change of basis

Use [the repeated test (1)](groups.md#responses-from-one-actual-graph) with $`t+2p+q\le n`$ and any fixed full-row-rank binary $`q`$ by $`p`$ right data matrix $`C`$. The contracted output on crossed orders $`A,B`$ is $`(w^\top Cv)(\lambda_A-\lambda_B)`$ with all $`2^a`$ readings distinct. For $`G\le qa`$ set $`d=\lfloor a/(24\log_2(4G/a))\rfloor`$. Fix admissible responses before sampling. [The rank test (6)–(12)](marks.md) gives one list of at most $`4d`$ arrays, before any right probes or marks. A uniform sample succeeds except with probability $`2^{-\Omega(ad)}`$.

At each physical gate independently keep its first slot, second slot or neither with equal probabilities. Write $`K`$ for the marked sum on the list. Except on a fraction $`2^{-\Omega(d)}`$ of marks, simultaneously for all dual systems $`w_k^\top C v_j=\delta_{kj}`$ and all subsets $`J`$ of right labels,

```math
 G+\mathop{\mathrm{rank}}\mathrm{Off}(K[J,J])
       \ge |J|(\lfloor d/64\rfloor+1).
```

Thus at counting cost the marked off-column rank must be $`\Omega(D^{3/2}/\log\log D)`$ even on a fixed positive fraction of the columns, chosen after seeing the marks. A bound of $`kG`$ on this rank for a fraction $`2^{-o(d)}`$ of marks already forces a gain if $`k=o(\sqrt D/(\log D\log\log D))`$. The random choices are observations in a proof. They need not be attainable gate states. A dense change preserves the alignment on repeated maps. On independently interleaved orders we use literal columns.

## What the minimum binary graph tests

[The split control (15)–(21)](control.md) is one tractable binary support in dimension $`5q^2`$ at dimension-minimum cost on every real price. A correlated subfamily of independent sign masks produces $`2^{q^2}`$ distinct literal order maps on an open box. In the exhibited graph every first-bank comparison responds in every nonzero right direction on both sides with suitable left probes. Retaining any subset of whole gates has joint off-column rank at most $`2q`$ after contraction. Yet almost every independent one-slot marking gives $`\Omega(q^3)`$ off-column rank after **any minimum redesign**, even allowing the bases to be chosen last. [The first-comparison lemma (13)–(14)](prefix.md) forces a prefix of independent prices with prescribed backward coefficients. Just the zero and singleton masks suffice for that rank test.

Among **all** $`2^{4q^2}`$ possible sign masks at most $`2^q`$ differences from a fixed reference can be repeated, even allowing separate right changes for each pair, for $`q\ge3`$. The aligned subfamily has only $`2^q`$ different readings in any one column. The required repeated family would have $`2^{q^2}`$ there. Thus total map count, literal alignment and a high marked rank can coexist at minimum cost. The control misses the column information tested by (23).

**First gap and next decision.** A cheap triangular graph could still have high entropy on every basis and high marked rank. No sufficient upper bound for either parameter follows here from size. A concrete test is to group consecutive gates in an optimized order into intervals of length at most $`k`$ and ask whether the off-column sums of these intervals can have a basis supported on gates of small joint sign entropy. At counting cost (27) requires at least $`a\log_2((q+1)/(1+8kG/a))`$ such bits for every partition. A polylogarithmic $`k`$ and an upper bound of $`(1-\epsilon)a\log_2(q+1)`$ bits on one such basis would give a polynomial gain. Challenge this with the true independently interleaved orders and input skips. The split example warns against replacing the interval sums by individual marked products. The unrestricted signed question and the lift question remain open.

## Dependencies and earlier guarantees

The proof uses the actual-order identity and the elementary ingredients reproduced in the linked notes. The other comparisons delimit the change. All repository pins below are in this run.

* [Ordered residuals (1)–(6)](../ordered-residuals/residuals.md), [right data (9)](../ordered-residuals/cuts.md#a-repeated-array-with-extra-right-data) and [control (15)–(18)](../ordered-residuals/controls.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef` supply the positions, two slots, extra data and first adverse test. Their summed crossing rank prices limited width. Here the entropy and rank bounds apply also at high width. For the earlier minimum split graph (15) here bounds even masks admitting one adapted aligned output direction by $`2^{O(q\log q)}`$ relative to a common reference.
* [Variation (3), (5)](../dense-mixtures/variation.md) and [directions (8)](../dense-mixtures/directions.md) at `663628d156324a360a8616f0441af114a80999f9` establish separation and cubic direction incidences for a common slack factorization. Incidence alone can overcount dense responses. [Their repeated control (32)](../dense-mixtures/repeated.md) has subcubic width on restricted prices with a freely designed addition. That witness does not supply an all-price scalar graph. Here we sum signed residuals across the true gates and test cancellation on paired orders.
* [Order span](../order-span/span.md), [two-bank controls](../order-span/controls.md) and [the simultaneous menus](../order-span/menus.md) at `9087907f83b202199f596ee833d80ce5690688dc` separate fixed switch directions, full span with cheap order subsets and changing backward responses. We use the full-span test to bound the control. The observation in (25) is the sign record of a basis of off-column matrices at positive orders. It requires no bound on the number or dimension of backward choices.
* [Binary support](../binary-ancestors/control.md) and [the raw spanning argument](../binary-ancestors/tree.md) at `f71967663872f154e5793101304ffe06f70b329c` give the exact split family and dimension test. [The cycle obstruction](../full-reading/matching.md) and [face restriction](../full-reading/strict.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` already exclude equality on induced long cycles. Here we need the possible first comparison and its actual backward coefficients under minimum redesign.

## Public comparisons and priority

* [Rónyai, Babai and Ganapathy, Theorem 1.1 and Section 3](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=2) ([JAMS](https://doi.org/10.1090/S0894-0347-01-00367-8)) give the polynomial zero-pattern method in (9)–(12) and (15). [Chatterjee, Ghosh, Gurjar and Raj, CCC 2023, Observation 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol264-ccc2023/LIPIcs.CCC.2023.2/LIPIcs.CCC.2023.2.pdf#page=7) ([preprint](https://arxiv.org/abs/2305.09973v1)) factor a linear combination of rank-one matrices through a diagonal matrix of their variables. The further steps here select one short list for every probe and bound low rank uniformly after random choices coupled by physical gate. No symbolic identity test is needed.
* [Weiß, Section 2](https://www.mdpi.com/1099-4300/24/1/42) gives the normalized threshold entropy used in [the projection proof](fibers.md#coverage). [Find and Boyar, v2, p. 3](https://arxiv.org/pdf/1305.3041v2#page=3) ([journal](https://doi.org/10.1016/j.tcs.2014.10.014)) impose preservation of supports along paths in cancellation-free XOR circuits. Our model permits loss of intermediate supports, arbitrary real signs and unrestricted affine reuse. The conditions on cancellations are measured on the crossed response matrices.
* The update in [Frank, 1975, entry P1](https://andrasfrank.web.elte.hu/pub/pub.html) is described for nonnegative integer weights in [Bodlaender et al., UU-CS-2003-038, proof of Lemma 18](https://ics-archive.science.uu.nl/research/techreps/repo/CS-2003/2003-038.pdf#page=19). Elimination on a chordal graph provides an upper construction. The first-gate necessity here is about **all** signed minimum representations. The original Frank text was not checked. [Korhonen, v2, Theorem 1](https://arxiv.org/pdf/2102.06901v2#page=2) ([ICALP](https://doi.org/10.4230/LIPIcs.ICALP.2021.87)) lower-bounds max-plus size in terms of treewidth and maximum degree. Its model lacks free signed affine maps.
* [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) bound virtual extension complexity by four times network complexity in their model. The conversion supplies no upper bound on sign entropy or on partial off-column rank after redesign. None of the work bounds here is asserted for arbitrary lifts.

**Priority open.** Searches on 30 December 2026 UTC covered the program index, cumulative history, local public text and semantic search, the academic graph and public source texts. Graph coverage included S2AG CS v2 of 10 November 2026 (CS to CS, citing years from 2020, abstracts from 2018), Crossref to arXiv from July 2026 and arXiv snapshot 316 through 29 December. References and incoming citations were checked under identified editions where resolvable. Coverage gaps include unresolved JAMS, CCC and SIAM journal or conference records, the Frank title, and empty outgoing results for the XOR and 2016 cumulative entropy records. Shared requests remained pending for pages of `1305.3041` and `2305.09973` and citations for `10.1090/S0894-0347-01-00367-8`, `10.4230/LIPIcs.CCC.2023.2`, `10.1016/j.tcs.2014.10.014` and `10.3390/e18070248`. The comparisons distinguish proof ingredients from the application. No priority or independent review verdict is claimed.

## Verification and reproduction

From the repository root with the pinned Lean 4.19.0 environment and its mathlib build,

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/aligned-columns
python3 -B "$d/checks.py"
python3 -B "$d/grid.py"
node graph/github_math.cjs "$d/"*.md
for f in "$d/"*.lean; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f") || exit 1
done
node --test graph/test_markdown_math.cjs
```

* [Small controls](control.md#finite-checks) and [finite projection tests](fibers.md#coverage) report the exact scopes of [checks.py](checks.py) and [grid.py](grid.py). They include all $`65{,}536`$ masks at size two and all $`65{,}535`$ nonempty subsets of a separate position grid.
* [Groups.lean](Groups.lean) checks the code for distinct readings. [Fiber.lean](Fiber.lean) checks the single matched column deduction for one slot. [Border.lean](Border.lean) checks the pivot identity and decoding step. [First.lean](First.lean) identifies the binary literal given the translated layer hypotheses. All five declarations passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`.
* Realization by actual continuations, rank and entropy estimates, asymptotics, the prefix proof outside the literal step, the control construction and the pricing deductions are hand arguments. The finite checks do not establish the asymptotic estimates.
