# Column stress tests and the formal deduction

[The candidate statement and hand proof](bound.md) were published at `48b9a1ba46f191c0d22847420851adaa68f4d7a7`. These checks keep the same constants. The formal argument discharges the first-hit moment inequalities by counting and uses just the ordinary full-range result as an external combinatorial hypothesis.

## Why a single deletion can cover every row choice

Here is the counting proof used in [Restriction.lean](Restriction.lean) and [Pin.lean](Pin.lean). A uniform ordered pair of bits specifies the indicated bit when the two agree and leaves it free otherwise. Choose these pairs independently for each table cell. For an arbitrary event of uniform mass $p$, let $q$ be the probability that at least one completion belongs to the event. Then $`p\le q^2`$.

Split on a bit. If the two sections have respective hit probabilities $`a\ge b`$, then each mixed pair at this bit allows the union of the sections and has conditional hit probability at least $a$. The equal pairs retain the respective sections. Induction, starting on the zero-bit cube, gives

```math
q\ge(3a+b)/4,\qquad p\le(a^2+b^2)/2,\qquad
(3a+b)^2-8(a^2+b^2)=(a-b)(a+7b)\ge0 .
```

Equivalently, while expanding the allowed coordinates one at a time, the square of the count of hitting codes is at least the original event size times eight per expanded coordinate. Unexpanded coordinates have equal pairs.

For the first-hit event of cylinder $`C_i`$, encode each hitting restriction by forcing every tested bit to the required value and saving the previous pairs on those positions. There is still a completion first satisfying rule $i$. Every completion satisfies $`C_i`$. Thus the index is determined by the forced code alone, as the earliest rule true on every completion. If two indices shared a code, each would have to precede or equal the other. With the index known, at most $`4^t`$ saved strings are possible and each recovers at most one original code. Consequently

```math
p_i\le q_i^2,\qquad \sum_i q_i\le4^t,\qquad
\mu\left(\bigcup_i (Y_i\cap C_i)\right)\le4^t\sqrt{\eta}
```

for the nested domains and tiny cells in (2). The last inequality follows by squaring the individual first-hit masses and using one copy bounded by $`\eta`$ and one by $`p_i`$. The formal proof uses the weaker (3) from the hand proof via $`q_i\le1`$ and $`4^t\le8^t`$.

The encoding follows the useful-rule argument of [Lovett, Wu and Zhang, Section 2](https://arxiv.org/pdf/1909.10658v2#page=8) and [Rossman, ITCS 2021, Section 3.2, equation (5)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol185-itcs2021/LIPIcs.ITCS.2021.70/LIPIcs.ITCS.2021.70.pdf#page=9), **EXTERNAL-PUBLISHED**. Rossman's weighting at free probability $`1/2`$ allows the better count $`3^t`$. Only three of the four pairs are possible on a tested bit before forcing, since a pair fixed to the opposite value could never hit the rule. The argument here pays for four for a simpler injection. No improvement to the published compression theorems is claimed.

## Scope of the machine check

[Project.lean](Project.lean), theorem `Localize.lower`, proves the rational implication for arbitrary finite coordinate and address types and any output type. Let $m$ be the size of the nonempty address alphabet and $D$ the graph size. Write $`h=2^{-d-2}/8^t`$. For $`t\gt0`$ the conclusion is

```math
0\le r,\quad 2r\le m,\quad 4\cdot2^d r^t\le m^t,\quad
\mathrm{Ordinary}(r,h),\quad w\ge t
\quad\Longrightarrow\quad 2^d\lt D .
```

* [Memory.lean](Memory.lean) encodes a source width below $t$ by `Fits`, a finite derivation by two-subcube covers and valid leaves. The hardness hypothesis is the absence of this derivation at the empty memory. Every such derivation is a DAG, and a finite DAG can be unfolded without increasing its maximum width. The transition forgets down to the intersection before querying new bits. Repeating a child is allowed.
* [Graph.lean](Graph.lean) encodes the input as $D$ reverse-topologically numbered vertices with a full root. The definition permits two arbitrarily overlapping children and one answer per leaf, valid on all pairs of its rectangle. Any finite DAG in the statement has this numbering. The interpretation of these encodings is by hand.
* [Rows.lean](Rows.lean) omits an explicit partition. Remove exactly the rows with no spread supporting group inside the current row side. If their total mass exceeded $`\delta`$, the largest eligible fixed pattern among those very rows would give such a group. [Columns.lean](Columns.lean) deletes the union of all tiny cells of width below $t$ in the common current column side. This includes any memory the proof may later select. The row support and column density are measured before the current deletion.
* [Step.lean](Step.lean) extracts a child retaining at least half of each side. Its entering row has one set of remembered positions that works simultaneously for all current columns. [Lift.lean](Lift.lean) charges a deletion on each side once per vertex, including the root, then applies the transition from the empty memory on the final live product. The root has no extra vertex cost.
* `Ordinary` is the [CCC 2025 full-range lemma, Lemma 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=8) at alphabet size two, spread $`r/2`$ and tolerance $`h^3/4`$, for every nonempty remaining coordinate set. It assumes column mass **strictly greater** than that tolerance. Projection is injective on the rows fixed on the discarded coordinates. Each projected table has at most the full number of completions, so projected column mass cannot decrease. The retained mass $`h^3/2`$ suffices. The empty coordinate set is handled directly. These reductions are checked in `Project.lean`.

For the hand substitution choose a common integer $`K\ge1`$ large enough for Lemmas 13 and 16 with binary logs. In the rational theorem take

```math
r=4K\bigl(\lceil\log_2(2n)\rceil+9t+3d+8\bigr).
```

This rounding is covered by $`4r\le192K(\log_2(2n)+t+d)`$ for positive $n,t,d$. Under (1), $`m\ge4r\,2^{d/t}`$ gives the two address inequalities and $`r/2\ge2K\log_2(4\max(2,n)/h^3)`$ gives the cited full-range hypothesis. The external theorem, rounding, asymptotics and width interpretation remain hand inputs. The Lean proof uses no external decision-list premise. Its printed dependencies for `Localize.lower` are `propext`, `Classical.choice` and `Quot.sound`.

## Adverse examples

1. **Disjoint small cells.** On $t$ bits, the $`2^t`$ different full patterns are disjoint of mass $`2^{-t}`$ and cover the cube. Tiny individual cells alone cannot justify a small total loss. On a common domain concentrated on the $15$ words of Hamming weight one, the tests for a one at each successive position have disjoint singleton intersections. Deleting previously encountered words gives decreasing domains with the same intersections. Each has ambient mass $`2^{-15}`$ and the union has mass $`15/2^{15}`$.
2. **Independent domains.** On twelve bits let each singleton be a different domain, each with an always-true rule. The union is the whole cube, whereas (2) at $`t=1`$ and $`\eta=2^{-12}`$ would give at most $`1/2`$. The failure is that a first match can come before the point is in the domain. The proof uses one common domain per vertex.
3. **Spread cannot be arbitrarily small.** For $`1\le s=\lceil r/2\rceil\le m`$ let the rows be $`[s]^n`$ inside the legal address product. Let $B$ consist of the tables with an all-zero block on the first $s$ addresses of at least one letter. Every row misses the all-ones pattern on $B$. The row set is $s$-spread and

```math
\mu(B)=1-(1-2^{-s})^n\ge \frac{n}{2^s+n}.
```

The inequality follows by expanding $`(1-2^{-s})^{-n}\ge 1+n2^{-s}`$. Thus a uniform full-range guarantee at column mass at least $`\eta/2`$ requires $`\mu(B)\lt\eta/2`$, hence $`s\gt\log_2 n+\log_2(1/\eta)=\log_2 n+9t+3d+6`$. This obstructs going beyond order $m$ in $d$ by improving the spread constant alone at this cutoff. The example tests the lemma on allowed subrectangles. It supplies no upper bound on any lifted relation. For the singleton address alphabet, Bob already knows the entire source word. With a fixed valid output choice for each word, a binary tree of unions of output classes has at most twice the number of used labels minus one vertices.

## Replay and prior-art coverage

From the repository root with the Elan binaries on the path and a built sibling Lake workspace `../math`, run

```sh
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize
python3 -B "$d/controls.py"
python3 -B "$d/replay.py" ../math
```

[controls.py](controls.py) checked all 65,536 events on four bits, 186,624 length-three lists on two bits with decreasing domains, and 151 ordered covers of a three-by-three product including 109 overlapping covers. It also checked the disjoint, singleton and nonnested examples and all 5,445 tables in the five indicated zero-block events. [replay.py](replay.py) passed from a fresh temporary output directory with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, warnings as errors. The workspace's own built modules are omitted from the search path.

SYNTH identified [de Rezende and Vinyals, full Theorem 2.1, equation (5)](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=6) as an explicit tunable-width triangle statement. The [earlier face calculation](../lift-gadget/width.md) at `c526cdd30b22cc79a0b7b541b6606d36d121f0f9` gives the squared-logarithm exponent at cubic-logarithmic range using the conference theorem, including equality of the chosen width and source width. In the present deduction the simulated width is strictly below $t$ throughout, so the equality case needs no imported lifting theorem. The general rectangle exponent here does not subsume stronger degree-based results for particular relations.

The shared program index and semantic search were checked for rectangle lifting and spread sets. Discovery also used DNF sparsification, sub-DNF and decision-list compression, plus web searches pairing these terms with rectangle DAG lifting. The partial local graph used S2AG CS v2 dated 2026-11-10, arXiv metadata through 2026-12-25 and Crossref links from 2026-07. The [LWZ preprint](https://arxiv.org/abs/1909.10658) and [STOC edition](https://doi.org/10.1145/3357713.3384241) gave one shared citation record with five citing works and no outgoing references. The [JACM DOI](https://doi.org/10.1145/3485007) and [Rossman proceedings DOI](https://doi.org/10.4230/LIPIcs.ITCS.2021.70) did not resolve in that local slice. The [Rossman preprint](https://arxiv.org/abs/2012.05132) had 21 references. The [CCC edition](https://doi.org/10.4230/LIPIcs.CCC.2025.36) had 11 S2AG citations, 43 references and 18 OpenAlex citing records in the December 27 snapshot. The cited proofs were checked in the linked primary versions. These incomplete searches do not settle priority or provide an independent review.
