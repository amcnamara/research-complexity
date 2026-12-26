# Width three with constant real mass and exponential unrestricted support

[Support and degree](projection.md) · [Real and integer constructions](prices.md) · [Surplus register](../../../../../../OBLIGATIONS.md)

**Decision · yes.** For every sufficiently large $n$ there exists a CNF with $`N=42n`$ independently assignable inputs and $`69n`$ clauses of exactly three distinct literals. Each input occurs at most eighteen times. One rational vector of violated clauses with literal refinements sums to one at every input, has absolute mass below $`88`$, degree at most $`n+11`$, and uses $`O(n)`$ bits per coefficient. **Every** such real vector, even with arbitrary joint masks, degree and precision, needs $`2^{\Omega(N)}`$ distinct nonzero masks. Minimum integer mass and minimum real support are both $`2^{\Theta(N)}`$. Uniform random bits give the additional lower bound eight on real mass since each term has probability at most $`1/8`$.

This is a candidate hand proof. The graph choice is nonuniform. The support argument works over any field, while the absolute costs concern real and integer coefficients. The rational, integer and degree optima are separate questions. No proof extensions, promise on the input bits, solver, or approximate identities enter the statement.

## What changes on the way from the original board

The [previous result](../ge-surplus-unrestricted/verification.md) at `8efb2165427260a5199ea0a8a669903801bc1ce9` uses $`2n^2`$ inputs and rows of width $n$. It proves exponential empty-row support even on partial matchings and gives an unrestricted full-list deduction from published theorems. Here we price the full list. The partial-matching test with truthful gates admits a short first-empty-root partition, so it cannot replace the full-list comparison.

| Encoding on $`2n`$ rows and $n$ holes | Inputs | Real mass upper | Exponent for minimum support and integer mass |
|---|---:|---:|---:|
| Balanced row trees, full board $D$ | $`4n^2-2n`$ | $`\sim (3\sqrt\pi/2)n^{5/2}`$ | $`\Theta(\sqrt N)`$ |
| Also report occupancy at holes $`D^+`$ | $`6n^2-3n`$ | $`3n^2+O(n\log n)`$ | $`\Theta(\sqrt N)`$ |
| Three choices per row, six per hole $S$ | $`6n`$ | $`O(\sqrt n)`$ | $`\Theta(N)`$ |
| Also report occupancy at holes $`S^+`$ | $`11n`$ | $`28+16n/(n+1)`$ | $`\Theta(N)`$ |

* [The sparse graph and lower bounds](projection.md) were published at `4ff6560c024fdab7759817a3a2e27590f3c28360`. At the fork joining two of the three live leaves, use the complement of the third. This sends every gate violation to a legal source or zero, including two within-row sources. It preserves support for all joint tests. For a hole tree the contraction keeps five independent bits. Substitute the true occupancy functions only for degree and apply the size bound on the compressed input cube. Degree is linear in $n$ even with all bits paid.
* [The upper calculations](prices.md) were published at `36184e3fa6577e02d6f9cb1c0a18405e9f702eee`. The first true gate on zero leaves repairs the old empty source at optimal local cost. Honest occupancy is unnecessary. Charge the discrepancy between actual and reported occupancy and expand a reciprocal in **positive** root literals. This gives the constant price in $`S^+`$ and reduces the dense real optimum by a factor of order $`\sqrt n`$. The leading lower comparison on $D$ transfers the reviewed one-double-row measure using the balanced top split. The table gives no matching real mass lower order for $S$.
* The integer upper on common balanced row trees partitions at the first row that makes a child subtree overflow. This needs only positive units, degree at most $`4n+O(\log n)`$ and $`2^{O(n)}`$ terms. It does not use within-row pairs. The sparse integer construction follows first marks for $`n+1`$ rows. The [previous one-axis upper](../ge-primal-actions/single.md) at `383308e24364d7e694154972f7a6edaefafa63d7` already gives $`2^{O(n)}`$ on the plain long-clause board. No action invariance is needed or claimed here.
* The exact-three statement splits each binary clause of $`S^+`$ at a separate paid input. Fixing those inputs recovers the support obstruction. Equal variable occurrences are a **separate** property of $S$, which has widths two and three. Biregularity alone fails on repeated small complete components with the same counts. Polynomial mass always forces exponentially many linear-bit denominators in an explicit reduced rational list. This leaves the binary-to-unary proof simulation question open.

## Prediction, controls and prior results

I recorded the affirmative row-tree prediction before testing, at starting revision `65630dd3303d7a1e816749b7dd9074c1f91bdf34`. I had authored the unrestricted and degree results, knew the sparse and polynomial calculus leads, and had seen the OR-tree suggestion. I expected a joint mask to be the danger to support and proposed testing contractions before nonlinear degree substitution. The later predictions concerned bounded right degree, then compensating for hole-root errors, then positive first overflow. These are extensions of that test. This is not independent review. On truthful gates with exactly one empty row, the bare false roots already sum to one. Omitting one check for a true parent with false children per row as specified in [the controls](projection.md) can instead make the input formula satisfiable.

**Edition and hypothesis checks.**

* [Potechin and Zhang, ICALP 2024, Definitions 5–9, Remark 10, Proposition 12 and Definition 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=4) permit both literal polarities and exempt Boolean and twin corrections. For monomial violation axioms, decomposing each multiplier gives the masks used here. Conversely factor each mask at a source and apply the free side identities. In that edition [§4 question 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) asks about surplus and functionality. Question 2 concerns ordering. Question 4 asks about large gaps between minimum size and total coefficient price, in either direction. [Appendix A](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=16) gives a finite comparison. See also [the 2022 version, §6](https://arxiv.org/pdf/2205.03577v1#page=19) and [the edition comparison](../ge-synth-attribution/sources.md) at `81dc31a6a25935f7d31ea10c7a7e9891fb00930c`.
* [Tripodo, Hexagon v1, 27 November 2026, Proposition 14 and Corollary 16](https://hexagonmath.org/pdf/2611.01187v1#page=6) give the functional surplus construction and threshold for the original clauses. [The indexed version](https://aixiv.online/abs/2611.03193) points to the same work. Equations (7)–(9) here give the calculation used. The [sharp original comparison](../ge-surplus-cube/cube.md) at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402` received [independent review](../ge-check-eight/review.md) at `18a4fce018db13d4aa7393dfa7f1f1cd96a1b0b7`. That verdict does not cover gates.
* [Mikša and Nordström, JACM 2024, Theorems 2.3 and 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38) and [Braulov, Filmus and Smal, arXiv v1, 22 December 2026, Lemma 3.1(a)](https://arxiv.org/pdf/2612.37676v1#page=10) already imply exponential support for $S$. The journal graph theorem corresponds to [2015 preprint Theorem 4.9](https://arxiv.org/pdf/1505.01358v1#page=20). See [the restriction formalization](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/Propositional/Algebraic/PolynomialCalculus/FunctionalPigeonholeSize.html) and [the parallel project deduction](../ge-primal-actions/arbitrary.md) at `83395b406d5b1e3b5216fb8df6889cfbe5b199fb`. Use graph functionality without onto, the sparse polynomial lemma over real coefficients, and degree transfer on the smaller formula. A lower bound against unweighted partitions alone would leave arbitrary signed vectors unresolved.
* The [related three-permutation graph](../ge-lift-alphabet/sparse.md) at `b9c28955f0ccf98774c1e5fccd3772daf8434cd0` uses a deleted hole with one surplus row. Two batches with simplicity here give the exact degree counts. [Two separate counters](https://doi.org/10.5281/zenodo.25449804), checked at abstract level, studies resolution lines for two group counters on a plain one-surplus formula. Its inputs, proof measure and conclusion differ.

**Priority open.** The whole-list comparison for ungated sparse boards follows by combining earlier arguments. The new candidates concern the complement projection, the gate prices including the positive-root reciprocal, the balanced dense leading transfer, the integer partition and the joint guarantees. I searched the program and semantic indexes, the academic graph and current primary texts for functional graph pigeonhole, restricted clauses and gates, polynomial calculus degree, hitting, subcube sums, total coefficient size and bounded occurrences. Some historical vectors were stale. Local S2AG coverage is the 10 November 2026 CS slice, Crossref links July 2026 and arXiv metadata through 25 December. The graph preprint and journal DOI returned the same 23 S2AG and 25 OpenAlex citations with overlap and no outgoing references. The earlier coefficient preprint had 27 S2AG references and one citation. The ICALP DOI had two OpenAlex citations. The conference identifiers and the December preprint lacked resolved S2AG keys in those lookups. Citation and edition coverage is incomplete.

## Replay and review boundary

* [Projection checks](projection.py) cover every ordered binary shape on three through eight leaves and every three-live placement, totaling 29,646 cases. They check 103,275 joint guard choices including two rows, 125,338 hole shapes with placements, and 25,488 integer evaluations of the polynomial identities.
* [Price checks](prices.py) test 43,688 local inputs with arbitrary gate values. They generate the rational lists through six holes and check legality, costs and degree. For the smaller cases the exact full-cube test clears denominators, squares the error and sums it via pairwise mask intersections. The sum is zero for $D$ through four holes, $`D^+`$ through three, $S$ through five, $`S^+`$ through four and the padded formula at three and four holes, including all $`168`$ inputs in the latter case. These cyclic finite graphs test the algebra without assuming expansion. The dense integer construction is enumerated through eight, with the squared test through five, the recurrence through selected sizes to 256, and sparse integer partitions checked through seven.
* [Projection.lean](Projection.lean) verifies arbitrary literal pullback, transport with supplied source images, the fork tables and gate polynomials. [Price.lean](Price.lean) verifies difference expansion, the reciprocal evaluation, count, branch and first-true identities. The ten declarations print only subsets of `propext`, `Classical.choice` and `Quot.sound`. The graph existence, construction of the global substitution, external PC and PCR arguments, completeness and complexity of the recursive partition, dual estimates and asymptotics remain hand arguments.

Replay from the repository root with Python 3, the Lean 4.19.0 repository pin and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-short
(
  set -e
  python3 -B "$d/projection.py"
  python3 -B "$d/prices.py"
  (
    cd lean
    export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
    for f in Projection Price
    do
      ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
    done
  )
  git show 8efb2165427260a5199ea0a8a669903801bc1ce9:"$(dirname "$d")/ge-surplus-unrestricted/overflow.py" | python3 -B -
  node graph/github_math.cjs "$d/"*.md
  node --test graph/test_markdown_math.cjs
)
```

## Next decision

Prioritize a statement-first independent test of the exact-three claim, especially the cost on all malformed hole reports and the variable count **before** applying the size–degree bound. A distinct question is whether minimally unsatisfiable bounded-occurrence formulas of width three can have polynomial real mass and exponential support. Constant mass cannot survive that change. For each clause a satisfying input of the other clauses would require at least one unit of absolute mass from its own terms. The present formulas contain redundant clauses.
