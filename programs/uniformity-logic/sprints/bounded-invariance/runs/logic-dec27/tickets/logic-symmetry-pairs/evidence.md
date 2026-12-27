# Checks and provenance of the ordered-pair count

## Fixed query on three successor tables

Let $T$ vary and $U$ be shared. For one unary predicate $P$ and one ordinary binary predicate $R$, use the following test.

```math
\begin{aligned}
 &\forall x\forall y\,\neg(T(x,y)\land U(x,y))\\[0pt]
 &{}\land\exists x\left(P(x)\land(\exists^{\ge2}y\,R(y,x)) \land\exists y\,(T(x,y)\land R(x,y))\right).
\end{aligned}
```

The two evaluations share every $`P,R,U`$ fact. The first conjunct detects coincident arcs. When $T$ is the reverse of $U$, the second conjunct alone decides the outcome. Incoming counts include the diagonal.

[Direct enumeration](pairs_test.py) loops over every ordinary table and shared path, evaluates the test on every possible first traversal and compares all ordered pairs. [The signed calculation](histogram_test.py) instead exposes one unordered pair at a time in the [histogram recurrence](tables.md). They agree in **every bin** indexed by the two answer bits and $`\lvert R\rvert`$. The table also gives weighted disagreement with weights $`2/5,3/5`$ for true and false $R$ facts, and unit weights elsewhere.

| Size | All labelled tuples | Ordered disagreements | Bases with both answers | Weighted disagreements |
|---|---:|---:|---:|---:|
| 1 | 4 | 0 | 0 | 0 |
| 2 | 512 | 16 | 8 | $`64/125`$ |
| 3 | 884,736 | 125,208 | 7,650 | $`283677696/1953125`$ |

At size three there are 6,246 bases with two true traversals and 1,404 with three, among bases with both answers. These give $`6246\cdot16+1404\cdot18=125208`$ pairs. The base counts here come from the direct test. The signed calculation only needs to produce pair counts.

For this fixed query the recurrence can evaluate the final test directly from the capped incoming counts, two bits recording an outgoing $R$ hit and two global bits recording collisions with $U$. The unary $P$ is used only in this final test so its eight assignments at size three can be summed there. The regression also retains $`\lvert R\rvert`$ for comparing weighted counts. It discards impossible degrees and markings when their failure is already forced. These finite tests have no logical input.

The code generates transitions from nonzero stored words. For the next label take each **distinct** record of the old unprocessed interval to its first position, keeping the suffix sorted. Charge the sign for crossing earlier odd records. Append one diagram and keep only targets already sorted within the new intervals. At the end of the stage for the new vertex require global sorting. This is precisely the set of predecessors used by the recurrence for sorted targets. There is no factor for the frequency of the moved record.

## A check for longer shared lists

For $`k\ge2`$ let the test say that the first successor equals at least one of the others, with no ordinary symbols. This is a disjunction of pointwise equality tests on whole tables. Write $`N=n!`$ with $`n\ge2`$. For any two different first choices $`T,V`$, a shared list giving the first answer true and the second false must avoid $V$ and contain $T$. Repetitions are allowed. Counting both polarities gives

```math
 2N(N-1)\left((N-1)^{k-1}-(N-2)^{k-1}\right).
```

[scope_test.py](scope_test.py) compares this directly with ordered enumeration. It obtains $4$, $540$, $22140$ and $49680$ respectively for $`(n,k)=(2,6),(3,3),(3,5),(4,3)`$. This checks the tuple convention independently of the recurrence.

## Adverse comparisons

* **Witness multiplicity.** At size three, select two incoming witnesses per vertex whenever the displayed threshold holds, just for one occurrence. A vertex of indegree three has three selections. The numbers of disagreeing pairs with selection multiplicities $`1,3,9,27`$ are respectively $`64080,49032,11376,720`$. Counting these expansions gives $333000$. The unique truth bits and capped counts avoid the surplus.
* **Colours.** Even the separate rule assigning distinct colours on every closed active neighbourhood has variable multiplicity. With $`T=U`$ traversing $`1,2,3,4`$, let $V$ traverse $`4,3,2,1`$ or $`1,4,2,3`$. Both pairs disagree for the test of equality with $U$. In the first case the two endpoints may share a colour, in the second all four colours must be different. With palette size $`c\ge4`$ the counts are $`c(c-1)(c-2)^2`$ and $`c(c-1)(c-2)(c-3)`$. [scope_test.py](scope_test.py) checks these counts for four colours and the equal-mass example in [the result](result.md#pair-mass-does-not-determine-support). This isolates the colour condition alone.
* **Signs of partial words.** [tokens_test.py](tokens_test.py) checks 6,561 ways to put eight specified arcs in the old word, new word or neither. This includes coincident and reverse directions. It tests the sign of moving adjacent vertices and all three possible positive multiplicities of a common marked exchange. On 738 triples of loop-free partial injections with exactly one missing input and output per symbol through size three, the sum over balanced markings equals the path indicator in each case. The total is $`1+8+216=225`$.
* **A wrong compression.** [lookup_test.py](lookup_test.py) deletes just the sign for sorting a predecessor word in the one-path count. Both computations retain the sign of appending a marked diagram. They first diverge at four vertices, where a marked triangle can coexist with the isolated source. Testing only up to three would miss this error.

| Size | Signed count | Without lookup sign |
|---|---:|---:|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 6 | 6 |
| 4 | 24 | 32 |
| 5 | 120 | 190 |
| 6 | 720 | 1,284 |

## Replay and limits

From the repository root run

```sh
t=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs
python3 -B "$t/tokens_test.py"
python3 -B "$t/pairs_test.py"
python3 -B "$t/histogram_test.py"
python3 -B "$t/lookup_test.py"
python3 -B "$t/scope_test.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$t/Tokens.lean")
node graph/github_math.cjs "$t"/*.md
```

[Tokens.lean](Tokens.lean) verifies two local sign laws on arbitrary token lists with the pinned Lean 4.19.0 toolchain. `Tokens.extend` and `Tokens.swap_blocks` report propositional extensionality and quotient soundness. `Tokens.adjacent` also reports classical choice. The first theorem permits replacing the earlier list by any permutation for computing the cross factor. The last specializes the abstract block rule to swapping adjacent numeric vertex labels in the actual comparison order.

The formal checks do not verify the translation of arbitrary logical syntax, the completed permutation sign argument, the histogram recurrence as a whole, or the bit bound. The finite tests are author checks on concrete cases. Independent review should first test the passage from a signed coefficient of one word to a different ordering in the old intervals, especially where several diagrams saturate the same threshold at both endpoints.

## Attribution and external scope

* [Kuang, Kůla, Kuželka, Wang and Wang, arXiv:2508.11515v1, Lemma 2.3](https://arxiv.org/pdf/2508.11515v1#page=6) give a weighted counting reduction removing counting quantifiers and cardinality constraints while retaining the axioms, citing Kuželka. Their [Corollary 4.3](https://arxiv.org/pdf/2508.11515v1#page=18) permits a linear order, its successor and a second independent successor. This includes two successor tables, since the first order is uniquely determined and can receive unit weights. See also [Tóth et al., arXiv:2608.10877v1, Corollary 4](https://arxiv.org/pdf/2608.10877v1#page=36) and their [version history](https://arxiv.org/pdf/2608.10877v1#page=3). The present question already needs three successor tables at $`k=2`$. Our proof uses no order comparisons and evaluates the counting thresholds directly.
* [Jeż, Michaliszyn and Witkowski, arXiv:2610.19943v1, Section 4](https://arxiv.org/pdf/2610.19943v1#page=10) count marked profile configurations and matchings for a fixed description, explicitly leaving out ordinary completions. Their [Lemma 3](https://arxiv.org/pdf/2610.19943v1#page=11) uses permutation signs and the parity of shared marks to cancel matching choices. We borrow the simultaneous cycle signs. We apply them before aggregating actual labelled tables. The [earlier local result](https://github.com/amcnamara/research-complexity/blob/f7b1b6485bbd5bfedf20cf6ef1acb0859369c97c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-many/result.md) used matching freedom to decide positivity with counting. Neither the global decision theorem of the preprint nor the earlier completion argument is a premise of the present algorithm.
* A related method for tracking signs across partial choices occurs in [Bodlaender, Cygan, Kratsch and Nederlof, Proposition 4.2](https://arxiv.org/pdf/1211.1505v1#page=22), on deterministic connectivity counting with a tree decomposition ([journal article](https://doi.org/10.1016/j.ic.2014.12.008)). Here the set of exposed pairs can include an arbitrarily large clique. Compression uses permutations inside the two intervals of vertex labels, without any bound on treewidth.

The proposed contribution is the signed compression by partial record words for counting actual tables with any fixed number of independent successors, including the exact ordered disagreement application. The argument is self-contained. It leaves the general inspector obligation open. A distinct question after review is whether an analogous count is possible with one visible order comparison as well as the arbitrary list of successors. The symmetry proof here treats only immediate successors.

**Search coverage.** Compared shared records, semantic paper search, the indexed Lean libraries and public primary versions. The local historical vectors were stale. Search terms included weighted first-order model counting, domain liftability, multiple successors, permutation signs, signed cycle counts and determinant counting. The academic index used S2AG CS v2 from November 10, 2026 with citing years from 2020, arXiv snapshot 316 with updates through December 25, and July 2026 Crossref-to-arXiv links. The local S2AG reference and citing counts were respectively 24 and 2 for Kuang et al., 0 and 1 for Tóth et al., and 31 and 0 for Jeż et al. These counts describe a filtered index. Coverage of older references and very recent preprints is incomplete. The connectivity paper had separate preprint metadata and no local match under its journal DOI. The statements compared use the preprint editions linked above. No later publication check or citation count establishes priority. Priority remains open.
