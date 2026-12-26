# LIFT handback · linear directed cost on binary inputs

**Candidate for independent review.** Yes. An explicit family on unrestricted binary pairs of total length $L$ has logarithmic PPA and SoML cost, a polynomial list of integer-weighted labelled rectangles summing to one over every field at every size, and **linear** PPAD cost. One set of answers serves all these claims. The [dense control](../ge-lift-allfields/handoff.md) at `2aa4f071a95e742e8a90e30a2b561fbb9d88e469` had directed cost $`\Theta((L\log L)^{1/3})`$.

There are fewer independent input coordinates per count layer. The logical matching graphs stay dense. Keeping disjoint coefficient lists for different count layers already gives directed cost $`\Theta(\sqrt L)`$. Sharing one list per input word type across all layers gives $`\Theta(L)`$. This is a communication result. It does not establish ordinary computational hardness or a general implication from a query lower bound.

## What changed

* [Local obstruction](neighborhood.md), revision `4d54e0844204dbe80c1a12c5705a0de787a8351b`. Fix all flags in a permanent row's neighborhood to zero. Bisection on two prefix lists finds a whole gate failure with at most $`q=2\lceil\log_2(4N)\rceil+4`$ additional probes. With the original degree $D=N/4$, exchangeable activity moments and residual budget, this forces at least $D-q-2$ distinct neighboring flags per permanent row at each of $m-1$ interfaces. The conclusion holds for arbitrary signed edge and prefix moments. A different activity law suppressing these holes is outside the obstruction.
* [Explicit map and lower bound](compression.md), revision `86052cc848cdbc923e710b37323c353816abf2ef`. For $`N=2^r`$, $m=Nr$, $k=40r$, the players own coefficients of three polynomials of degree below $N$ in total. Alice supplies one address word and Bob two table words per logical bit by local evaluation. Each bit is the parity of $k$ selected entries. On any set of at most $D+3$ logical positions all three word lists have exactly their old product law. Average the real rank-one factors on **separate** fibers. Expand the truncated logical test times the whole label predicate before pulling back, so (8) suffices even for arbitrary rectangles. This gives the control's full mass bound on a submatrix with $L=120m$ before padding. This map is polynomial-time uniform and can use many input probes locally.
* [Sparse physical support](masks.md). A second map uses $80r$ Index reads per bit with overlapping sets of positions. Choose a polynomial public list nonuniformly so that symmetric differences retain at least half the incidences through size $N$. Apply the sign estimate on the surviving coordinates. The same exponents now hold with $`O(\log L)`$ physical bit probes per label. The list is fixed before seeing any inputs. Only the proof of existence uses randomness.
* [Cost ledger](costs.md). For $g$ groups the physical lengths are $120gm$ and $15360gm$ respectively, with $g=1$ or $g=m+2$ in the two comparisons. For either map let $p$ be the reads per bit, $F$ the answer count, $R$ the infimum of total maximum-entry mass in labelled real rank-one sums and $U$ the minimum signed unit count. Then

```math
 \chi_K\le8F\,2^{3p},\qquad
 \frac{2^m}{48N^6}\le R\le U\le 8F\,2^{3p}2^m,\qquad
 \frac{m-\log_2(96N^6)}3\le\mathrm{PPAD}^{cc}\le m+O(\log L).
```

These bounds price even the individual binary reads. The upper certificates use a single integral identity, specializing to any field after the length is chosen. The graph guarantees include every label, every isolated sink, and the exceptional root. No promise about the logical assignment is given to the players. The evidence rules out recovering sublinear directed cost solely from polynomial field partitions and logarithmic parity and acyclic communication. Conversion of a **short signed unit** list to a directed graph is a different question.

## Comparisons and attribution

1. [GKRS, Remark 9 and Definitions 13–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) give the partition direction and communication conventions. [Li, Pires and Robere, Theorem 39](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) separate the decision-tree intersection involving SOPL and PPA from PPAD. That separation alone gives no linear communication lower bound on the same product with polynomial all-field partitions. [Sherstov, Theorem 4.3](https://arxiv.org/pdf/0906.4291v1#page=17) is the spectral comparison. We use the single-character calculation of the dense control. Polynomial evaluation for limited independence is standard, for example [the interpolation construction in §2](https://www.cs.columbia.edu/~rocco/Teaching/S24/Scribe/2024-02-27-scribe-notes.pdf#page=4).
2. [Mackenzie, v1, Theorem 1.1](https://arxiv.org/pdf/2609.28691v1#page=3) retains near-maximal deterministic protocol-tree complexity on a smaller submatrix of a total Boolean function. Our object has multiple legal answers and the required lower bound is on endpoint graphs. We exhibit the submatrix by retaining the two-sided projections needed by the labelled mass witness. [Kayal et al.](https://doi.org/10.4230/LIPIcs.CCC.2026.30) and [Kayal, v1, Theorem 2.1](https://arxiv.org/pdf/2612.38660v1#page=2) concern query measures and coordinate restrictions. Here each local map can combine many coordinates.
3. [Biswas and Nenadov, v2, Theorem 1.1](https://arxiv.org/pdf/2506.07700v2#page=3) give high degree for fixed cardinality constraints on suitable odd-order expanders. The obstruction here uses variable activations with prescribed joint moments and duplicated ports. A bound for a fixed perfect matching principle does not supply these moments. The [UNARY count calculation](../ge-unary-diagonal/core.md) at `604a353e62029a5818e4719f4b43290ac5fbd43d` already has the shared activity recurrence. We import the specific grouped-error bound and the explicit wiring from the dense control, including the [acyclic argument](../ge-lift-acyclic/lines.md) at `018a6d196205662a8ba51484f867a991abc176e5`. The sparse map uses [the previous parity substitution](../ge-lift-fields/condensation.md) at `5bc9b9779e659aaba87e049424b8e22fbc74686d`, extending its role to the real mass bound.
4. [Braulov, Filmus and Smal, v1, Theorem 4.1](https://arxiv.org/pdf/2612.37676v1#page=13) attribute the separate proof-system separation of Signed and Weighted Hitting to Cavalar, Göös, Riazanov, Sofronova and Sokolov. We claim no priority for that statement.

Search included program and historical records, semantic and academic search, references, citing papers and primary texts under limited independence, signed rectangles, endpoint communication, hardness condensation, XOR recycling and matching on sparse graphs. The historical vectors were stale. The 10 November 2026 S2AG CS slice, with citing year at least 2020, returned 42 citing records for GKRS, ten for Li–Pires–Robere, 14 and 11 for the [pattern matrix](https://doi.org/10.1137/080733644) preprint and journal records, 21 for [Razborov](https://doi.org/10.1145/2858790) and 13 for the [Berkholz–Nordström preprint](https://arxiv.org/pdf/1612.07162v1#page=6). These counts overlap. The [ICALP record](https://doi.org/10.4230/LIPIcs.ICALP.2016.57) and [matching journal DOI](https://doi.org/10.1137/25M1767200) did not resolve locally. The Mackenzie and Biswas–Nenadov preprints gave 21 and 30 references and no citing records. Crossref links from July and arXiv metadata through 25 December leave material gaps, including no S2AG linkage for the December preprints. **Priority remains open.**

## Reproduction and coverage

Use Lean 4.19.0 with sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root, with the parent revisions above for the corresponding directories, run

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-sparse
base="$d/../ge-lift-allfields"
for file in "$base"/counts.py "$base"/controls.py "$base"/wires.py "$d"/*.py
do
  python3 -B "$file" || exit 1
done
.research-cache/venv/bin/ruff format --check "$d"/*.py
.research-cache/venv/bin/ruff check "$d"/*.py
(
  export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in "$d"/Projection.lean "$base"/*.lean "$d/../ge-lift-acyclic/Cascade.lean" "$d/../ge-synth-intersection/Endpoint.lean"
  do
    (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$file") || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Projection.lean](Projection.lean) verifies the splitting of evaluations after completing the tested nodes to a list of distinct points, the reindexing into slices, preservation of a normalized correlation bound under separate product projections, and the whole-label triangle bound from a supplied pointwise expansion. All five printed axiom lists are `propext`, `Classical.choice` and `Quot.sound`. The four inherited files replayed with 21 printed lists using subsets of those axioms. The [endpoint file](../ge-synth-intersection/Endpoint.lean) is present at the acyclic pin. The identification with binary words, the moment estimates as a whole, the Fourier tail, mask existence, sparse obstruction and full protocol accounting remain hand arguments.
* [Local enumeration](holes.py) checked 572,418 assignments across all tested degrees and port placements and exact falling-factorial bounds for four sizes. The dense control's 16,850 moment checks, scalar and sign controls, and graph examples replayed.
* [Projection tests](projection.py) checked all 2,560 physical Gram entries for ten short supports on a 16-by-256 product, exact reindexing for a signed product and the failure of using only pairwise fair logical bits computed by Alice. On a separate 191-bit logical control, each of the two maps used 96 binary input pairs. Each covered all 144 labels and 16 oriented gate patterns. The acyclic audit visited 242,508 vertices on one pair per map. Evaluation gave 9,360 sinks including 27 isolates, covering exactly 88 legal answers. The line masks gave 4,101 sinks including 11 isolates, covering exactly 85 legal answers. The examples have their own small parameters and do not certify asymptotic hardness.

**Next decision.** Seek independent review of (6)–(10) on the compressed product, in particular whether the short projections suffice for the entire legal support and whether a competing directed graph could evade (14). No independent verdict is claimed here. A distinct follow-up would require an explicit polynomial-time uniform construction with logarithmic physical probes as well as linear directed cost. The sparse version currently establishes existence of the required mask lists.
