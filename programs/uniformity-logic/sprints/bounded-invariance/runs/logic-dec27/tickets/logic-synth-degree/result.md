# Bounded degree makes both growing-minority tests decidable

**Candidate under symmetry and the bounded inspection endpoint.** For every fixed maximum degree $D$ there is a single deterministic computable inspector, polynomial in the unary horizon for each fixed sentence, for **both** thresholds

```math
 \lceil\log_2(n+1)\rceil \qquad\text{and}\qquad \lceil\sqrt n\rceil .
```

At a positive size $n$, one labelled simple undirected graph must supply at least that many distinct first vertices of each truth value. The ordinary first-order sentence has equality, adjacency, two reusable variables and a unary singleton for the first point. There is no access to the other labels. The degree bound constrains every candidate graph. Tests are exact and use no randomness.

This works for existence through the bound and for a **prescribed size**. For each fixed degree and sentence, the two sets of successful exact sizes are either both finite or both cofinite. A small success does not imply eventual success.

## Why the algorithm terminates

Write $`A(n,k)`$ for existence at size $n$ with a fixed lower requirement $k$ on both signs. For quantifier rank $q$ set

```math
 B=\sum_{i=0}^{q+1}D^i,\qquad K=B+D+2,\qquad
 L(s)=sB+2D+6,\qquad h=8(B+1).
```

1. **Preserve the marks.** The [induced subgraph lemma](locality.md) retains $s$ distinct named vertices in at most $L(s)$ points. It preserves even joint two-variable sentences of rank at most $q$ with these flags. Keep their balls and a small supply of positive-degree vertices with incident edges, handling isolates separately. With only one other variable fixed, a distant move needs a neighbor, equality or a distinct nonneighbor. This is why the supply suffices. The induced restriction never increases a degree.
2. **Inclusive query.** Exhaust sizes through $`\min(N,L(2h))`$ at their own thresholds, returning no for $N=0$. At a larger witness with requirement $k$, keep $`\min(h,k)`$ marks per sign. The threshold at the new size is at most that number. The [cutoff proof](sizes.md#through-a-bound) also applies to any nondecreasing positive computable sublinear threshold with its own choice of $h$.
3. **Exact query.** At $`n\ge2Bk+5`$, [the size transfer](sizes.md#a-transfer-between-exact-sizes) reduces to a fixed requirement $`k'=\min(k,K)`$ at size $`2Bk'+5`$ or one more to match parity. Otherwise enumerate at the original size. In the large positive-degree case, copy a rooted ball for each needed vote and fill the remaining slots. Rare isolates and the parity of a matching require separate treatment. For either assigned threshold all enumerated sizes are at most $`(8B+5)^2`$. In particular the common eventual answer is $`A(2BK+5,K)`$. More generally, exact and inclusive inspection work for every polynomial-time unary threshold $`f(n)=o(n)`$, even with downward jumps.

All size parameters are computed from the supplied syntax and degree cap. Enumeration checks one symmetric edge table and every first point on it. For the two assigned thresholds the [cost bound](sizes.md#exact-algorithm-and-growth) is polynomial in the unary input plus a computable description cost with exponential factor $`2^{O(B^4)}`$. This is a decidability and uniformity result. It makes no efficiency claim about that preprocessing and assumes no effective exponent for any hypothetical full order inspector.

## What changes at exact half

The one-root locality comparison still describes the answer at a vertex of a large graph. Requiring exact half can force all positions to cooperate. The construction of many separate votes may introduce too many points of one sign. [The comparison with the receiving ticket](balance.md) gives two tests.

* Requiring two private leaves per true start implies $`3b\le n`$ for $b$ true starts. Disjoint three-vertex paths and up to two isolates meet both sublinear thresholds eventually at degree two. Exact half never occurs.
* A local rule requiring letter zero here and one at the horizontal image cannot hold at every cell. In the receiver's degree-three encoding, a two-cell example yields 107 true and 321 false starts. Both assigned comparisons pass. The receiver uses equality of counts to enforce global coverage.

This answers the growing-minority question independently of the exact-half decision. It does not rule out a full-inspector reduction. Such a transfer to these bounded-degree minority tests with the required uniform costs would itself give the full inspector. See [primary results, pinned evidence and scope](sources.md).

## Verification and replay

From the repository root run

```sh
set -e
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree
for f in local transfer cells
do
  python3 -B "$p/$f.py"
done
for f in TwoNames Sizes
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/$f.lean")
done
node graph/github_math.cjs "$p"/*.md
```

* [Marked types](local.py) tested all 131,068 combinations of labelled graph through five vertices, nonempty set of flags and depth zero through three. Of these, 196 restrictions reduced size. It also tested 224 seeded graphs with 194 strict reductions, overlapping balls on a path and adverse cases for reserves, isolates and cloning. The comparison refines the sets of neighbor and distinct nonneighbor types on both graphs together.
* [Exact transfers](transfer.py) checked the small positive core, parity with rare isolates, nine two-way changes of size and count, cutoffs in 81 degree and rank settings, final successful cycle sizes and the private-leaf bound through six points. [The cell test](cells.py) uses the original pinned `logic-symmetry-degree/ports.py`, verifying its digest. These are finite controls.
* [Two-variable formulas](TwoNames.lean) proves the move lemma, agreement by induction and the initial-center conclusion assuming the ball correspondence and reserves. The syntax uses the left variable for unary atoms and binds the right one, with exchange for the opposite roles. Self equality and loop tests are constants on simple graphs. [Size arithmetic](Sizes.lean) proves the inclusive cutoff given compression, the positive population bounds, padding by edges and a three-vertex path, and the degree-one parity choice. Lean 4.19.0 reports only `propext`, `Quot.sound` and, for some theorems, `Classical.choice`.
* Construction of the geometric correspondence, extraction and assembly of graphs, translation from ordinary syntax and resource accounting remain hand proofs. The earlier independent review of unrestricted graphs gives no verdict on this result. Independent review and priority remain open.

For review, challenge the nonedge response when both variables are far from every mark, then try changing the number of isolates across the saturation point while transferring to an odd prescribed size.
