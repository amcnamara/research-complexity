# Random transitions in one fixed order still need sixteen rim bits

Candidate for [structure and alternative](../../../../../../OBLIGATIONS.md) · independent review and priority open

## Decision and quantifiers

At radius nine the worst-case minimum is **sixteen truthful bits** with error at most $`1/3`$ separately on every legal candidate under every eligible completion. The answer holds for constant or polynomial width with no repeats. One placement works for all graphs and changes. Even allowing the choice of placement **after** seeing the graph and change cannot reduce the worst-case minimum.

Use the [signed routing](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#the-directed-grid) for any valid-source input. The candidate contains the whole real corner and selector, followed by the true bits of a single fixed placement on the maximum-norm shell of radius nine. No centre labels or repeated coordinates are supplied. The selection is the same for every address and both selectors. Apply a whole-cube bijection fixing zero and the first bit, with bounded forward and inverse row sizes and no occurrence restriction. Preprocess the description and choose one sequence of physical positions, independent of the coins and the candidate. Randomness may correlate all transitions. The layout is fixed before the draw. Only legally completed words are used. In particular the proof cannot fix a favourable order for each random outcome.

Number bits as in [the position convention](products.md), starting at the southwest site. The exact criterion for a placement to work universally is to meet every row of [this 26-row table](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/Cover.lean). It has 1,568 optimal placements. One is

```math
\{9,12,33,37,39,42,63,69,77,80,101,104,106,113,131,137\}.
```

* **Sufficiency.** The [earlier local test, including the closed bottom row](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/table.md) is deterministic. With inverse cap $b$, at most $`37b`$ physical probes suffice for this mask. It reads each at most once. The same scan can ignore all remaining slots in a full pass. The state stores at most $`37b+O(1)`$ bits and the random cost is zero.
* **Necessity.** The first sixteen rows are disjoint pairs. In fact [one graph and one three-input involution](products.md) handle every missed row. A fixed part of the input holds **all** supplied observations, and the only varying physical positions hold single copies of vertex bits. Full membership or its complement is exactly independence in a sparse auxiliary graph, on the entire resulting cube of candidate words.
* **Error.** For each order, [one distribution on that cube](index.md) gives a data word before a cut and asks for one of its bits afterwards. This distribution works for every random outcome. If the width is $w$ with $D$ distinct repeated names, then $`D+\log_2 w=\Omega(m)`$. At zero repeats the stronger counting formula is $`w^3\ge(32/27)^k`$ with $`k=\Omega(m)`$. Thus an exact pairwise splice argument is unnecessary for the randomized exponential bound.

Here $m$ is vertex length. The word length for placement $M$ is $`d=2(m+6)+1+|M|`$. Charge the radius and 144-bit selection table in the description. A copy in each word adds its full cost and does not help the lower bound. All proposals, the actual label circuit including fixed shifts, and the two changes of coordinates have $`O(m\log(m+1))`$ printed bits at fixed locality. The adverse graph has locality eleven, or six for one prescribed missed row. A fixed transition tape with $F$ extra visits costs $`O((d+F)(\log(d+1)+w\log(w+1)))`$ bits. The lower bound permits arbitrary candidate-independent preparation, even if revealed to both parts of the scan. Any candidate-dependent memory crossing the cut must be in the state. The special randomized upper bound below prices its shared preparation separately.

## The threshold for fingerprints

| Permitted changes and randomness | Minimum at constant width | What changes |
|---|---:|---|
| All bounded two-way changes, even with unlimited shared choices | 16 | Products in three-input rows force the index test |
| Linear changes with bounded two-way rows and shared transition choices | 14 | Two parity tests verify the remaining comparison |
| Linear changes with bounded two-way rows and only fresh private randomness | 16 | Prefix distributions must stay separated |

The second and third rows already hold for the class of involutions with row size at most two. Any bijection with either cap at most two is affine by balance and linear when fixing zero. The minima in these two rows are worst cases over classes admitting the two-input examples.

[The fourteen-bit placement](fingerprint.md) separates the type with a long carry directly. The other three types permit a linear equality test on the actual address. Drawing two independent rows uses $`2m`$ random bits, $`O(m)`$ prepared coefficient bits and one full read of the candidate, with error $`1/4`$. Alternatively [a polynomially prepared list](sharing.md) uses $`O(m^2)`$ printed bits and $`\log_2 m+O(1)`$ random bits with error below $`5/16`$.

For fewer than sixteen bits the earlier linear example forces $`D+5Sw=\Omega(m)`$ when the steps share at most $S$ random choices in addition to fresh coins. With fourteen observations and zero repeats, this gives a matching width tradeoff $`\Theta(1+m/S)`$ for the linear class. To see the upper bound, take the list of power-of-two length $`L=O(m)`$, choose the largest power of two at most $`\min(S,L)`$ for the shared part of its index, and draw the remaining index bits privately at initialization. Carry only the private part in the live state. This multiplies the constant width by at most $`\max(1,2L/S)`$, leaves the index uniform, and uses the same printed list. The transition for a private index uses its coefficient pair for the current position. If one insists on explicitly expanding all state transitions, the tape cost above applies to the resulting width. In particular the private-only model can use polynomial width for the fourteen-bit scan. The main sixteen-bit result is independent of how shared tables are charged.

## Scope, prior exposure and remaining decision

I authored [the exact comparison](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/checks.md) and earlier truthful-label tests. Before the new comparisons I predicted sixteen would persist under pointwise error. My competing test was the small random fingerprint for the earlier parity restrictions. That test succeeds. Replacing parity by edge products and using an induced matching makes the whole distribution honest. This requires a different argument from assuming that a pair of inputs defeating each deterministic scan would also defeat a mixture.

The result supplies a charged membership test and an obstruction for a particular verifier. All lower-bound graphs have only blue endpoints. Their unrestricted common bit is constant zero. No step forces a separator on complete descriptions to verify a proposed face, preserve a particular order, or pay even one of these scan costs. Such a necessity result controlling arbitrary sharing and all completions on mixed inputs remains missing. This is a structural result with no claim about the unrestricted complexity of PPAD or the class goal.

A distinct next question is whether the minimum survives allowing the **order itself** to depend on coins. The distribution used here selects an induced matching after choosing the order. It need not be hard for a mixture of orders.

## Comparisons and priority

* [Kontogiannis et al., v3, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23) give the signed endpoint correspondence. The particular rim, the 26 comparisons and the deterministic upper bound come from the linked repository results. The projected data and full physical address matter here.
* [Roughgarden, Theorems 2.4 and 3.1](https://theory.stanford.edu/~tim/w15/l/w15.pdf#page=33) treat one-way Index and public equality tests. The [Kremer–Nisan–Ron erratum](https://doi.org/10.1007/s000370100003) concerns simultaneous communication. We use a direct one-message counting argument. [Nayak, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093#page=2) gives the random access encoding rate. [Bova and Slivovsky, v1, Theorems 6–7](https://arxiv.org/pdf/1411.5494v1#page=11) use cut structure in graph formulas. [Sauerhoff](https://doi.org/10.1007/s00037-001-8193-z) studies randomized ordered diagrams for stable functions. [Sauerhoff and Sieling, Theorem 7.4 and proof](https://arxiv.org/pdf/quant-ph/0403164#page=42) explicitly use the early state to answer an index query in a different diagram model. Here only a subset of early positions needs to be queryable after fixing the others. The application realizes them on the legal inputs of each missed comparison in one graph.
* Reducing a shared random tape to a short list is classical. Compare [Newman, 1991](https://doi.org/10.1016/0020-0190(91)90157-D), [Roughgarden, Theorem 4.9](https://theory.stanford.edu/~tim/w15/l/w15.pdf#page=69) and the [classical shared randomness construction in Buhrman et al., introduction](https://arxiv.org/pdf/quant-ph/0102001#page=2). The charged list here keeps both tests linear, so each physical position has just two parity updates. The converse uses a single truthful direction of the earlier splice.

I searched the scoped and historical indices by operation and semantic similarity for ordered scans, truthful rims, independent sets and random access. The historical index warned of staleness. The academic searches used S2AG CS v2 dated 10 November 2026, arXiv 316 through 25 December and Crossref to arXiv July 2026. I checked titles, references and citing records under preprint and available published identifiers, including the correction. Some records had no references in the subset, and the stable-functions journal record had no citations there. The comparisons to the original randomized stability paper and the correction use the abstract or indexed excerpts. For the index and sampling steps the linked full proofs and the self-contained arguments above supply the details. Edition equivalence, later corrections and coverage of related partial functions remain incomplete. Priority is open.

## Replay and coverage

Use the pinned Lean 4.19.0 toolchain with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Standard Python checks the inherited program bytes against `ec5fe6f210eba371b7b05dde9d4431155740303f` and the inherited modules check their own pins.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim
python3 -B "$d/products.py"
python3 -B "$d/fingerprint.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Index Products Fingerprint; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$d/$f.lean"
  done
)
for f in "$d"/*.md; do node graph/github_math.cjs "$f"; done
node --test graph/test_markdown_math.cjs
```

* [products.py](products.py) checks 32,768 representative vertices, all 26 modes at cap three and the 22 diagonal modes at cap two. The 12,288 actual addresses include all observations, verdicts and signs. All 70 balanced cuts of the small graph give 512 index queries.
* [fingerprint.py](fingerprint.py) verifies the disjoint packing and 768 placements passing the additional sufficient conditions among 15,488 optimal diagonal masks. It checks 16,380 address comparisons, the integer potential with four-bit symbols, and all 4,095 nonzero twelve-bit differences in a two-coefficient example.
* [Index.lean](Index.lean) checks the finite inequalities including averaging over a uniform finite shared seed. Its six theorems report `propext`, `Classical.choice` and `Quot.sound`. In [Products.lean](Products.lean) `query` is axiom-free and `twice` and `coincidence` use `propext` and `Quot.sound`. In [Fingerprint.lean](Fingerprint.lean) `balanced` is axiom-free, `half` and `two` use all three listed axioms and `loss` uses `propext`. Geometry, graph wiring, matching choice, the reduction to a message, list construction and probability-vector packing remain hand arguments with the indicated finite checks. Independent review is outstanding.
