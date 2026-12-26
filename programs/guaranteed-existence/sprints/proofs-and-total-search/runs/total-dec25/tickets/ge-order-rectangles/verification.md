# ORDER handback on alternating rectangles

**Candidate answer.** Quasipolynomial real mass is impossible on the independent square. The mass and support bounds hold already when testing equality on inputs with no alternating rectangle. Over the full cube there is also an exact degree calculation.

| Cost minimized separately on side $n$ | Real coefficients | Integer coefficients |
|---|---|---|
| Total absolute coefficient sum | $`2^{\Theta(n)}`$ | $`2^{\Theta(n)}`$ |
| Support after merging | $`2^{\Theta(n)}`$ | $`2^{\Theta(n)}`$ |
| Maximum degree | $3n-2$ | $3n-2$ |

Use one fixed identity for one on all $`2^{n^2}`$ assignments. Each term is any literal product containing an all-one row, an all-zero column or either alternating rectangle. All cells are independent. The model allows both polarities and arbitrary further fixed cells. Count each distinct consistent set of literals after merging across all designations. There is no degree or precision restriction on the mass lower bound and no approximation, slack, extension, promise of comparable pairs or dynamic inference in the full problem. These are candidate hand proofs awaiting independent review. The test concerns static identities. Deciding which pattern occurs by inspecting the input is a different resource.

## Review order

1. **Primary pin.** [matching.md](matching.md) at `1eaa5b794a8f94825e351deb886681a83ccc937e` contains the entire lower argument (12)–(18). On an $m$ by $m$ block assign each positive monomial the indicator that its fixed edges admit a perfect matching. Check the two-edge cancellation in (13)–(14), particularly the deficient cut when two separate extensions could both work. This functional is supported on ordered inputs and has total mass zero. The first-color restriction in (15) and its sign give mass one, keep row responses up to sign and annihilate the other two types of term. The same signed weighting is used for all columns.
2. **The main risk is (16)–(17).** Optional edges are the negative literals. All edges outside the fixed and optional sets stay absent. Test the projected fractional matching polytope for every subset of the optional set. Check relative interiors including the origin, rank-deficient cones, exact supports of optional coordinates, the volume argument in the chosen coordinates and signed additivity under the common refinement. The finite difference retains just the cells with positive weight on every optional edge. The resulting $`16^m`$ estimate allows arbitrary degrees. A product of four-by-four examples actually needs exponential dependence on $m$.
3. **Application.** Check the mass-one restriction placement with independent samples on the two sides. The maximal matching belongs to the fixed comparison pattern before placement. Its selected endpoints must cover an internal perfect matching for a nonzero response. A disjoint matching outside the block pays for the tail. Equation (18) costs at most $`(5m/n)^m`$ per product regardless of coefficient. A union bound gives exponential support. Multiplying by the mixed coefficient estimate gives the separate real mass claim. These give at least $`2^{\lfloor n/10\rfloor}`$ terms and $`2^{\lfloor n/160\rfloor}`$ absolute mass on row terms alone at the respective thresholds.
4. **Independent route to a weaker conclusion.** [words.md](words.md) at `04303b72c9ca58d807bf92fbabc664af78ee80f0` and [bounds.md](bounds.md) at `0bbf622d34a4266156360d669c6c280c395a7553` use formal shuffle integration and the same placement idea. Check the cost of moving an exact differential onto either neighbor, tie convention, deadline expansions and factorial normalization in (1)–(8). That route suffices for exponential support, exponential integer mass and a $`2^{\Omega(\sqrt n)}`$ lower bound on real mass. It also handles arbitrary observations given the order of the marked vertices. The matching proof has no dependence on this basis or its norm.
5. **Degree.** [degree.md](degree.md) at `72d60e643b30a47e719a36622f4df64427c180ee` gives (19)–(22). Check averaging after **one designation per term**, then the full difference on the input with a free second row and all remaining rows constant. For the upper direction, the first reduction in (21) is valid on ordered inputs alone. The discrepancy has to be corrected on the whole cube. Every chord in the first correction lies in the original star. Later a missing edge in a broken circuit costs one cell and the fan of chords costs at most $n-2$ more. The final independence argument tests all orientations produced by joining components. This gives a distinct integer list of optimal degree, with support and binary size $`2^{O(n\log n)}`$ and a more generous bound on unary cost. We have not proved the exponential upper for mass simultaneously at optimal degree.

## Exact tests

**Restricted matching.** [matching.py](matching.py) and [Matching.lean](Matching.lean) at `427c3b6714f62c72dacd44e6f152653f9920966c` address (13)–(17). The script permutes rows and columns of the positive set only, keeping every choice of optional set for each representative. It enumerates perfect matchings directly. For each optional set it compares a subset difference transform with the signed cone count.

For that second computation, give successive edge rays heights distinct powers of two. The script excludes subsets of the fixed edges containing the more expensive alternating half of any cycle on those edges. To see the rule, represent a vector by nonnegative weights on the rays of the chosen support and minimize height. A heavier alternating half allows a decrease by transferring along the cycle. Conversely the difference with a cheaper representation gives a circulation, after orienting the two signs oppositely. Decompose it into simple cycles by extracting the minimum flow along a cycle each time. One cycle must admit a strict improvement. No simple cycle ties under these heights, and two distinct optima would also give such a cycle, with either direction available at their midpoint. Thus the allowed supports give the unique minimal representations on their open cones. Each allowed support is a forest.

For optional set $N$ and allowed forest $F$, the cell in (17) is nonempty precisely if $`G=N\cup F`$ is nonempty and every edge of $G$ belongs to a perfect matching in $G$. Averaging such matchings gives strictly positive weights. Conversely for any fractional matching, find a perfect matching in its support by the row criterion and subtract its minimum edge weight, iterating on the common remaining vertex sum. This expresses the original weights as a convex combination. The open cell dimension is
```math
|G|-2m+\#\text{components}(G).
```
Indeed the edge incidence matrix has rank $2m$ minus the number of components, by changing sign on column vertices and computing the left kernel. Since $F$ is a forest, its residual coefficients are unique. Projection to optional coordinates preserves dimension. This calculation tests the geometric argument with a specific triangulation, using no general-polytope or numerical routine.

| Side | Positive classes | Differences tested after symmetry | Patterns covered | Zero | Maximum magnitude |
|---|---|---|---|---|---|
| 1 | 2 | 3 | 3 | 1 | 1 |
| 2 | 7 | 39 | 81 | 47 | 1 |
| 3 | 36 | 1,935 | 19,683 | 15,289 | 2 |
| 4 | 317 | 390,815 | 43,046,721 | 38,828,007 | 4 |

**Word test.** [words.py](words.py) at `12b8e8c03cbe6e47272d82a185511bde9961f7b3` extracts the coefficient by reduction. It then counts mark placements directly on the original words. For $m=7$ it tests 35,616 records of $m-1$ ordered marks, from 2,168,166 selections on words with nonzero weights. The sum of absolute word weights is 91,967,836. The script pushes actual label permutations down to full matrices through side four. The peak over all ternary patterns at sides one to three, and over all 531,441 ternary completions of a fixed positive row at side four, is one in each case. This is a different normalization and functional from the matching table.

**Degree test.** [degree.py](degree.py) at `f01fdf1fdc0e7ac313afb04d50772f7b196aa1eb` checks (20) through side 64 by exact summation. It also expands the integer construction, verifies the violation in each emitted term and checks the identity on every matrix through side four. Counts are for this particular ordering of the reductions.

| Side | Inputs | Degree | Support | Mass | Maximum coefficient magnitude |
|---|---|---|---|---|---|
| 1 | 2 | 1 | 2 | 2 | 1 |
| 2 | 16 | 4 | 8 | 8 | 1 |
| 3 | 512 | 7 | 89 | 89 | 1 |
| 4 | 65,536 | 10 | 1,664 | 1,668 | 2 |

For comparison [the earlier enumeration](../ge-order-local/matrices.py) at `a9f569f7f83eeba01539fb01ba79940da86c8333` gives mass 307 at side four. None of these instance costs purport to be optimal in mass.

**Comparison tests.** [comparison.md](comparison.md) and [control.py](control.py) at `a68df00f0c482be7db3e8b57e382f10ae48f32dc` treat the cheaper control and the first proposed simulation. I wrote the earlier paired projection and the exponential competitor and had seen the balanced proof before this ticket. I initially expected a signed balancing argument could select a single representative. A first-zero comparison indeed costs only $2n+1$ terms, but (23) on a single priority branch already needs $`2^{i-1}`$ mass and support. The general bound removes the dependence on that branch. A complete expansion of a quasipolynomial signed-unit proof into legal products must pay exponential fanout in total and at some occurrence. With the diagonal and opposite-cell promises restored, a tournament triangle needs just one extra cell and the reviewed quasipolynomial construction works. The control checks also reproduce the mixed coefficient $-4$ for both corner settings.

## Formal scope and replay

[Matching.lean](Matching.lean) proves `alternatingSupport` and `mixedCoefficient` for (17) given the signed partition counts and the unit contribution of each cell. Its `diagonal` lemma proves the two-edge cancellation given monotonicity and the swap and cut premises. [Degree.lean](Degree.lean) proves `differenceFormula` and `nonzeroShare` for the reciprocal difference in (20), and `chordBudget` for (22). All six declarations checked with warnings as errors and zero trust. The axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The geometric partition, matching arguments, probabilistic restriction, shuffle algebra, proof expansions and their interpretation remain hand arguments.

Replay from the checkout root at handback. I used Python 3.14.0 with the standard library and Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling build.

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-rectangles
for f in words matching degree control; do
  python3 -B "$d/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  for f in Matching Degree; do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Prior work and receiving claim

* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 30, §4 question 2 and Appendix C Theorem 32, give the coefficient convention and the original $`2^n-n`$ tournament competitor. Compare the [reviewed upper](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` and [reviewed lower](../ge-check-thirteen/review.md) at `3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f`. The independent matrix has different legal observations. The tail estimate uses [the restriction moment (5)](../../reports/2026-12-26-053558-truncated-mass.md#two-estimates-on-the-same-restriction) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431`.
* The ordered inputs are the lonesum matrices. See [Knuth, *Parades and Poly-Bernoulli Bijections*, §§7–8 and 17](https://cs.stanford.edu/~knuth/papers/poly-Bernoulli.pdf#page=18) for the equivalence and the two types of winning side. The present question charges absolute literal coefficient cost on this domain and on the entire Boolean cube.
* [Beniamini and Nisan, v2, February 2020, Theorem 1](https://arxiv.org/pdf/2001.07642v2#page=2) and [journal edition](https://doi.org/10.1007/s11856-023-2505-9) treat the perfect matching polynomial, and [Beniamini, CCC 2022, Theorem 2](https://doi.org/10.4230/LIPIcs.CCC.2022.1) treats the dual. Equation (16) needs uniform bounds when both present and absent edges are fixed. See [the side conditions](matching.md#published-comparisons). The published formulas at the two extremes alone are insufficient for this argument.
* [Dorpalen-Barry, v2, February 2023, Theorem 1](https://arxiv.org/pdf/2104.02740v2#page=3) and [journal edition](https://doi.org/10.1016/j.jalgebra.2022.11.010) give the Varchenko–Gel'fand basis and relations. The use of sources, the cost of splitting circuits into legal four-cycles and the equal-share test are additional deductions in this model.

I searched the historical and program indexes using alternating rectangles, bipartite orientations, first-zero selection, matching coefficients and broken circuits. Program vectors were available while historical vectors were stale. I also used public search and the academic graph, checking references and citations for the preprints and publication identifiers. S2AG returned 11 citations and 18 references for the matching polynomial, five and 35 for the approximate-degree paper and one and 27 for the ordering preprint. It had no linked record under the ICALP DOI or for the cone paper. The ICALP OpenAlex lookup returned two citing records. The S2AG CS v2 snapshot is from November 10, 2026, Crossref links to arXiv from July 2026, and arXiv metadata through December 25, 2026. Coverage of other fields, editions and recent articles is incomplete. The mathematical arguments are independent of priority, which remains open.

[The later multipartite comparison](../../reports/2026-12-26-085058-alignment.md#a-bridge-between-the-two-ordering-families) at `4f9571b403acd0f8ac00f386604c9600f133c7d2` uses the square result as a candidate lower bound on the second largest part. This is a receiving application. No part of the present proof depends on it.

**Next decision.** Check (12) from the single primary file, in particular (16) on arbitrary partially specified graphs. Check (19) separately. A distinct question is whether the two optima in order of growth can coexist, namely an integer list of mass $`2^{O(n)}`$ and degree exactly $3n-2$. Neither the earlier exponential list nor the degree argument establishes that joint claim.
