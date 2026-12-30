# When can intervals save order information?

**BRIDGE · signed obligation · candidate.** Consecutive groups alone give no general saving, even with a constant rank bound at every cut. A separate condition on the rank of the signals entering many groups **together** gives a polynomial gain on the correlation hull. For bounded group length the strongest condition below forces $`\Omega(D^{3/2})`$ physical maxima. The unrestricted gain remains open.

## One graph, two tests

Let $`D=n(n+1)/2`$ and take the hull of all singles and unordered pair products of an $`n`$-bit word. One deterministic acyclic graph returns its scalar support to any fixed finite uniform absolute error on all real prices. Charge $`G`$ physical binary maxima once each. Real affine operations are free. Allow biases, raw skips, arbitrary signed reuse, depth and redesign. The homogeneous limit on rays has the same labels. All signs, including ties, refer to that limit. The entropy below is under a uniform test distribution. No randomness, supplied order or extra output is assumed for the graph.

Use $`t`$ selectors, $`p`$ left labels and $`q`$ right labels, all proportional to $`n`$ with sum at most $`n`$. Fix the right order and let each of $`a=tp`$ left positions range independently from zero to $`q`$ at its selector. There are $`(q+1)^a`$ orders. The [test and boundary identity (1)](boundary.md) use one price family, all weight increments and actual incident continuations at the specified winning prefixes. The crossed derivatives are computed for every pair on one table. In a whole-gate sum retain the entries between **different** input and output right columns. They sum to zero over the graph.

**Selected intervals at generic weights.** Choose any topological order, partition into consecutive intervals and take any subfamily spanning these off-column sums. Write $`E`$ for its physical labels and $`h_E`$ for their joint ternary sign entropy. Let the omitted lengths be at most $`k`$. Subdivide the selected intervals into pieces of length at most $`\ell`$. At a common generic center let $`r`$ be the affine dimension of the incoming gap values stacked over all pieces, with raw terms included and local triangular terms removed. The coefficient subtraction can be optimized within each piece. By [equations (1)–(7)](boundary.md) we have

```math
 a\log_2\frac{q+1}{1+8k(G-|E|)/a}\ \le\ h_E\space
 \le\ r\log_2\frac{2\mathrm e\,2^\ell |E|}{r}.
```

Use zero for the upper bound at zero rank. The left side can use the ranks at both ends of each omitted interval, retaining all direct raw contributions. The right side counts the ternary patterns of linear forms replaying the small pieces. These two ranks measure different tables.

* At $`G=O(D\log D)`$ and polylogarithmic $`k`$, **every** choice needs almost the full $`a\log_2(q+1)`$ bits. On every subset of at least $`(q+1)^{\epsilon a}`$ orders, for fixed $`\epsilon\gt0`$, even a basis chosen for that subset needs $`r=\Omega_\epsilon(D\log n/\ell)`$. [Equations (25)–(28)](condition.md) also give the average version after revealing up to $`(1-\epsilon)a\log_2(q+1)`$ bits and choosing intervals anew. This permits deleting gates whose signs were supplied, for forward replay only.
* Finding just one choice with $`r\le ca`$ for fixed $`c\gt0`$ gives $`G=\Omega_c(a(q/(k\,2^{c\ell}))^{1/(1+c)})`$. This is a polynomial gain for polylogarithmic $`k`$ and $`\ell=O(\log\log n)`$. Under the additional condition $`|E|\le a\,\mathrm{polylog}\,n`$ the bound becomes $`\Omega(D^{3/2}/\mathrm{polylog}\,D)`$.

**Complete record at equal weights.** The winning face still determines the positions. The right histograms cost $`O(a)`$ bits and leave at most $`a`$ varying raw coordinates. Include them in any record of entropy $`O(a)`$ and set aside any gates whose ternary signs it determines. On each part substitute for those hinge variables using [equation (25)](condition.md#elimination-for-the-sign-count). In the resulting matrix from remaining hinges to gaps, subtract arbitrary strictly lower triangular matrices within consecutive blocks of length at most $`\ell`$. Let $`\bar\mu`$ be the mean rank of what remains. By [equations (20)–(22)](equal.md) and [the strengthened test (29)](condition.md#an-averaged-cubic-test-without-the-generic-perturbation),

```math
 \bar\mu=O(D/\log n)
 \quad\Longrightarrow\quad G=\Omega(D^{3/2}/2^\ell).
```

No bound on the number of supplied signs is needed. They all count toward the information budget, and their gates still count toward $`G`$. At bounded length the price is cubic in $`n`$. At $`\ell=O(\log\log n)`$ it reaches the stretch scale. On a partial basis one must account for additional information lost at ties. [Equations (23)–(24)](equal.md) exhibit a minimum split-graph design where every basis of **one fixed partition** sees only histogram information at equality and gains $`\Omega(a\log q)`$ conditional bits under a small perturbation. Pairing the new labels avoids that obstruction.

## What fails after optimizing the intervals

Take $`p=t=q`$ growing and the [chordal stable-set family (8)–(11)](paths.md). Its dimension and minimum cost are both $`d=2tq(12p-1)`$. A single linear price map with small rational coefficients gives exactly the crossed scores of the true interleavings on an open weight box. Every destination is present. Data comparisons have dense footprints and full column rank after reshaping the price and option arrays. At the test there is a tied option simplex with actual winning vertices.

For **every** dimension-minimum signed redesign, every topological order and every compatible continuation choice, compare the following on the same labels and grid.

| Groups | Joint entropy of a basis of off-column sums |
|---|---|
| Consecutive of length at most $`k\le 2p`$ | At least $`(1-O(k/q))a\log_2(q+1)`$ for every basis |
| Arbitrary groups of at most eight | At most $`O(a)`$ for a suitable grouping in each design, zero in one design |

The [proof (12)–(16)](redesign.md) uses both orientations of adjacent orders to isolate each threshold. Cancellation at one regular threshold requires a complete quartet in a bank. Copies separated on a path can be brought together only by peeling in opposite orders, which covers at most $`O(k)`$ pairs per path. The span of the exceptional contributions can hide only $`O(ka)`$ additional thresholds. This uses the forced first comparison in each successive minimum graph. It does not rely on a particular drawing of a circuit.

One minimum design has [maximum cut rank at most seven (17)](width.md). Another has a cut of rank $`2tq`$. In the former, bounded-length blocks can have joint formal incoming rank of order $`G`$ even though their actual two-gate observations have dimension at most $`a+tq+1`$. In **every** minimum design the record of the exceptional comparisons, regular spacers and right histograms costs $`O(a)`$ bits and leaves zero interaction in (25). Thus the cubic scale of (29) is attained on this family. Its dimension is already cubic. The control disproves an inference from the order readings, minimum design, short groups and individual cut ranks alone. It neither represents correlation support nor rules out a saving specific to that hull at counting cost.

## Dependencies and the remaining decision

* [Ordered residuals (1)–(4)](../ordered-residuals/residuals.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef` supply the simultaneous derivative comparison. The [cut bound (7)](../ordered-residuals/cuts.md) gives $`G w_*=\Omega(D^2)`$ for maximum cut rank $`w_*`$. A bound $`w_*=O(D/\log D)`$ alone yields only counting scale from that product. A joint formal rank bound at the same scale across all bounded blocks is a stronger hypothesis and gives cubic work here. The [independent cut review](../check-cut-sum/review.md) at `10f5582a179c2b292fb90ee959cf2af95eaf2d3c` covers the earlier rank sum and wiring result only.
* [Aligned columns (4)](../aligned-columns/groups.md), [the projection and basis bounds (23)–(27)](../aligned-columns/fibers.md) and [the minimum first comparison (13)–(14)](../aligned-columns/prefix.md) at `f3b947c9fa4466bb130342dbd6fb838bc00831b8` are the direct premises. The changes here are the two boundary terms, the upper count from combined inputs, and a binary obstruction to converting arbitrary groups to intervals. The [raw spanning argument](../binary-ancestors/tree.md) at `f71967663872f154e5793101304ffe06f70b329c` underlies the first comparison.
* [Scalar records, Section 3](../scalar-records/records.md#3-signed-scalar-work) at `4912abeb9d7a7895ca7728534c7d49556113ffff` gives the homogeneous limit and whole-face test. [Order span (1)–(2)](../order-span/span.md) at `9087907f83b202199f596ee833d80ce5690688dc` already forces $`tpq`$ scalar positions when one bank has fixed linear surroundings. Here the graph may change the linear maps by successive switches. The local upper counts use ranks on the actual orders or on a conditional substitution.

**First gap.** No argument forces a cheap interval basis or small combined input rank for an unrestricted graph at $`G=O(D\log D)`$. A distinct next test is to use a single cheap record of gate signs on the true order grid and try to force low rank of the remaining interactions in (25). For instance, it suffices on some $`(q+1)^{\epsilon a}`$ orders to get $`O(D)`$ observed rank on selected subdivisions of length $`o(\log n)`$ with polylogarithmic omitted lengths, allowing signs fixed throughout that subset to be removed. This would contradict (26) at counting cost. A control testing that inference needs both the small budget and the same simultaneous crossing identities. The cubic chordal example deliberately lacks the small budget. There is no conclusion here about arbitrary lifts, bounded price boxes or the unrestricted signed target.

## Literature and attribution

The proofs are author deductions. The counting, elimination and entropy tools have prior sources.

* [Masden, v1, Theorem 14 and Lemma 16](https://arxiv.org/pdf/2207.07696v1#page=4) ([journal](https://doi.org/10.1137/24M1646996)) identifies cells by sign sequences in the canonical ReLU complex. Reading codimension directly from the zeros requires genericity and supertransversality in that lemma. We use all ternary cells and do not infer codimension from zeros. [Montúfar, Ren and Zhang, v2, Theorem 3.12](https://arxiv.org/pdf/2104.08135v2#page=11) ([journal](https://doi.org/10.1137/21M1413699)) give a product bound for linear regions of deep maxout networks with effective dimensions from preceding layer widths. Our restrictions concern stacked inputs on selected labels across many cuts and may change with a charged record. [Zaslavsky's arrangement monograph](https://doi.org/10.1090/memo/0154) is historical context. The ternary upper bound needed here is proved directly by insertion.
* For the chordal weight update see [Frank, 1975, entry P1](https://andrasfrank.web.elte.hu/pub/pub.html) and the nonnegative integer version in [Bodlaender et al., UU-CS-2003-038, proof of Lemma 18](https://ics-archive.science.uu.nl/research/techreps/repo/CS-2003/2003-038.pdf#page=19). The all-real identity on the controlled family is proved in (8)–(10). The lower estimate concerns all signed representations of minimum cost. [Korhonen, v2, Theorem 1](https://arxiv.org/pdf/2102.06901v2#page=2) ([ICALP](https://doi.org/10.4230/LIPIcs.ICALP.2021.87)) uses treewidth and maximum degree for max-plus circuits, without free signed affine reuse. [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) upper-bounds virtual extension complexity by four times network complexity in their model. Their stated comparison gives no estimate for the combined incoming rank.

**Priority unresolved, 30 December 2026 UTC.** Compared the program and cumulative history, lexical and semantic searches, primary texts and the offline academic graph. Topics included sign sequences, arrangement counts, maxout regions, signed reuse, cut ranks and elimination. S2AG CS v2 of 10 November 2026 has CS-to-CS links with citing years from 2020 and abstracts from 2018. Crossref-to-arXiv coverage is from July 2026 and arXiv snapshot 316 runs through 29 December. Checked references and citations under preprint and publication identifiers where available. The ReLU and maxout preprints were locally indexed, with 21 references and 24 citations for Masden, 40 and 48 for Montúfar et al. Their journal DOIs and the monograph DOI were unresolved in the S2AG slice. A refresh for Masden returned 34 incoming links but failed on references. Shared requests were still pending for the three DOIs and arXiv `2104.08135`. The original Frank and Zaslavsky texts were not checked. The [previous comparison](../aligned-columns/result.md) records coverage gaps on the other models. No identity of preprint and published versions is assumed.

## Verification and replay

These are hand proofs with four local Lean lemmas and finite checks. No independent verdict on this ticket.

* [Boundary.lean](Boundary.lean) verifies `endpoints` and `replay`. [Missing.lean](Missing.lean) verifies `sparseCover` and `sameBlock`. Lean 4.19.0 with trust zero reports `propext`, `Classical.choice` and `Quot.sound` for the first three, no axioms for `sameBlock`. Graph normalization, application to actual gradients, entropy counts, path classification and the conditional bounds remain hand arguments.
* [values.py](values.py) checks nine centers and 12,588 crossed scores with scaled integers. An initial position indexing error in the check was corrected before publication. [projection.py](projection.py) checks 6,912 projected subsets and 1,024 path orders. [cuts.py](cuts.py) replays the two schedules on 630, 1,504 and 2,556 vertices. Their maximum ranks are respectively 19, 33 and 37 with late merges and seven with early merges. [refine.py](refine.py) tests 64, 625 and 7,776 assignments for one selector. None of the finite tests enumerates all minimum graphs.

From the repository root with the pinned Lean dependencies built, run the following commands.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/interval-entropy
for f in values projection cuts refine; do python3 -B "$d/$f.py" || exit 1; done
node graph/github_math.cjs "$d/"*.md
for f in "$d/"*.lean; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f") || exit 1
done
node --test graph/test_markdown_math.cjs
```
