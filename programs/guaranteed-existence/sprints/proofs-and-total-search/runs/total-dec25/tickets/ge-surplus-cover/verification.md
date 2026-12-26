# Growing covers · decision and verification

[Surplus register](../../../../../../OBLIGATIONS.md) · [Stars](stars.md) · [Covers](cover.md) · [Interpolation](masks.md) · [Worst case](matching.md) · [Bounded degeneracy](sparse.md)

## Decision on the question

**Candidate for review.** Polynomial mass does not follow from matching number $`O(\sqrt{n\log n})`$. On $`2n`$ rows take the same $`c=\lceil\log\log n\rceil`$ disjoint stars on the holes in every row, each with $`\lfloor(n-c)/c\rfloor`$ leaves, and leave the remaining vertices isolated. Omit exactly the edges of these stars. There are fewer than $n$ omissions per row. Both the matching number and minimum cover size are $c$. By [the star test (6)](stars.md) the cost is superpolynomial even if one charges only empty rows. Adding all other omissions incident to the centers preserves this conclusion. Conversely a fixed cover suffices. Thus **bounded size is the exact polynomial threshold** for a family omitting every pair meeting a prescribed cover.

The identity is pointwise on the full Boolean cube. All empty rows, all collisions between rows in one hole and every within-row pair outside the common omission graph remain sources. Both polarities, arbitrary conjunctions and arbitrary real cancellations are allowed. Each lower bound pairs a single signed measure with the whole identity. In particular no refinement is required to use the same extra literals in different terms. The star witness already works on inputs with at most one mark per hole and at most two per row. All upper identities cover arbitrary multi-hit boards.

| Review target | Main claim and dependence |
|---|---|
| [Equations (1)–(6)](stars.md) | The counterexample uses one orientation coin per leaf, permutation averaging for positive pins and row deletion. It is independent of the other estimates here. |
| [Equations (7)–(11)](cover.md) | An identity for every graph with a cover of size $c$ costs at most $`K^{c+1}n^{5/2}(n/c)^{c/2}`$. It simultaneously pays at most $`K^{c+1}\sqrt n(n/c)^{c/2}`$ for empty rows. It uses a plain proof on only $`c+1`$ selected rows and their cover entries. |
| [Equations (12)–(21)](matching.md) | The same orders hold as upper bounds with matching number $k$ in place of $c$, up to the absolute exponential factor. The graph reduction uses one endpoint of each matched edge and at most $`2k`$ exceptional holes. The derivative step uses the [finite interpolation proof](masks.md). When $`k\to\infty`$ and $`k=o(n)`$ the largest log cost at matching number $k$ is asymptotic to $`(k/2)\log(n/k)`$. |
| [Equations (22)–(26)](sparse.md) | For any fixed bound on the number of earlier neighbors in a suitable order, the numbers of later neighbors give a necessary and sufficient polynomial test in (23). This classification includes forests with unbounded degree. It uses the star and two-hole tables and a separate upper construction independent of (7)–(21). |

### Checks that change the argument

* **Pins.** For two leaves, prescribing one label from each pair and letting the center take their mates gives absolute mass $`5/4`$. The star construction starts at three leaves. Short stars in the classification instead use the four-label pair test.
* **Eligibility.** The number of rows missing all holes outside the cover can be smaller or larger than the count inferred from empty ordinary holes. The signed excess term in (8) handles both directions. In (18) the inferred count can even be negative, so the calculation interpolates at safe occupancies and charges an explicit remainder. A test that used the reciprocal literally on all boards would fail.
* **Multiple marks.** Pair counting alone overcounts a row with all three marks of an omitted triangle. The alternating clique count corrects this. The sign masks agree with raw coincidence on collision-free columns. Their exact correction on other columns in (25) is essential.

## Comparisons

* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), published 2 July 2024, Definitions 5–9 and 13, Proposition 12 and [§4 question 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) give the underlying count and the surplus question. Theorem 2 and Appendix B Theorem 29 give a plain upper bound of $`2^{5(c+1)}`$ on $c$ holes and $`c+1`$ rows. We give the local divide-and-conquer argument used here. The cost of applying it to many possible row sets is accounted for by the factorial telescope.
* [Tripodo, Hexagon 2611.01187v1](https://hexagonmath.org/pdf/2611.01187v1), [version posted 27 November 2026](https://hexagonmath.org/2611.01187v1), is a preprint. Theorems 2–3 give exponential plain mass at a bounded ratio and a plain log lower bound of order at least $`n^2/m+\log n`$. Proposition 14 and Lemma 15 handle full functionality at ratio two with a polynomial upper bound. The intermediate graph need not follow either endpoint. Lemmas 8–9 are the row deletion method in (5). The coupling and activity charge in (14) follow Lemmas 17–18. The derivative and exact finite extrapolation in (15) let us charge the count-dependent residual (20). The needed arguments are given here, with no reliance on the preprint's formal artifacts.
* [The prior pair result](../ge-surplus-pairs/verification.md) at `bd1f3cc7eb5377897df38dfe73c472fd5c0222c1`, pending independent review, contains the [fixed-cover split](../ge-surplus-pairs/blocks.md), the calibrated pair table and [product derivative](../ge-surplus-pairs/upper.md). At a matching of size $c$ the earlier threshold gives polynomial mass for $`c=O(\sqrt{n\log n})`$. Removing still more sources shows necessity at general matching number, but the new stars refute the proposed sufficiency even with the same number of disjoint edges. The general fixed-cover split prescribed row identities and cost $`O_c(n^{c+5/2})`$. Equations (7)–(11) aggregate row sets and correct the count without a separate choice of a row for every cover hole. The current proofs include the pieces needed for the new bounds.

The starting revision was `5e093c6af268bdf6ac6ef5e670d3a9506b469d33`. Searches of the program, semantic and academic indexes used omitted pairs, vertex cover, partial functionality, row deletion, star arboricity and total coefficient size. The S2AG computer science subset is dated 10 November 2026, Crossref links July 2026 and arXiv metadata through 25 December. Both citation directions for [arXiv 2205.03577](https://arxiv.org/abs/2205.03577) returned 27 indexed references and one citing work on unary Sherali–Adams. The ICALP DOI was present in title search without an S2AG citation key. External searches revisited the primary statements and recent preprints. The discovery indexes are incomplete, especially for other editions and new citing works. Priority remains open. No priority claim attaches to the elementary decomposition into star forests.

## Replay

From the repository root use Python 3, the repository's Lean 4.19.0 pin and the built Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-cover
(
  set -e
  for f in stars cover masks matching sparse
  do
    python3 -B "$d/$f.py"
  done
  node graph/github_math.cjs "$d"/*.md
  node --test graph/test_markdown_math.cjs
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in Signs Cover Remainder
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
```

* [Stars](stars.py) builds the actual signed table. All $`59640`$ three-leaf mask classes up to leaf permutation were tested against the extreme center subsets. The largest absolute masses by number of positive leaf pins were $`1,11/18,4/9,7/12`$. The distinct-count polynomial was checked at leaf counts two through five. At four holes every copied word weight was compared under each available deletion. Total mass was $`764/105`$. Combining two three-leaf stars gave $`122156/9009`$.
* [Cover](cover.py) checks each unmerged local term for actual source pins and enumerates the local truth tables through three cover holes, including $`4096`$ boards for three. It composes the signed local terms and subset coefficients on labeled boards through two total holes. It checks the count and reciprocal on all row multisets through four holes, including $`490314`$ multisets per cover size at four. That last calculation uses permutation multiplicities and the local identity's value of one.
* [Masks](masks.py) checks $`450`$ derivative monomials through ten rows. The conditional bin sum has been evaluated by enumeration for $`85,1555,37449`$ assignments at $`h=1,2,3`$ respectively, including cases with more active bins than holes.
* [Matching](matching.py) finds a maximum matching independently by enumeration in all $`33867`$ labeled graphs with one through six vertices and checks the split. It expands the interpolation polynomials and subset coefficients on $`4572`$ count tuples. Among them $`1355`$ had $`b\lt k+1`$ and $`3457`$ had a nonzero correction. These are algebra checks including tuples outside the board range.
* [Sparse graphs](sparse.py) checks the clique correction and forest decomposition in all ordered graphs through five holes. Sign sums were enumerated for sets of up to four holes with two rows and three holes with three rows. On three rows with three holes there were $`64`$ collision-free cases, all exact, and $`166`$ differences on the other $`448`$ inputs. Using the closed sign formula, the corrected integral gave one for all $`13728`$ graph and row multiset combinations with three holes.

[Signs](Signs.lean) proves `SignedStar.form` and `SignedStar.bound` for the orientation recurrence after conditioning. [Cover](Cover.lean) proves `Cover.denom` and `Cover.repair` for the real falling factorial under the stated denominator hypothesis. [Remainder](Remainder.lean) proves `CoverRemainder.telescope` for arbitrary real counts and proxy sequence. All five `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`. The translations from board tests, the signed extension, the interpolation and collision expansions, the graph arguments, integration and asymptotics remain hand proofs. The finite tests are internal checks. None is an independent confirmation.

## Next decision

First challenge (1)–(6) on its own, especially arbitrary positive pins after the two permutations and empty-row restrictions after restoration. The general upper work is separable. For (12)–(21) try to break the derivative coupling or the subsetwise cancellation before summing across empty-hole masks. For (22)–(26) check the case of overlapping cliques with repeated rows and the short-star label budget.

A distinct unresolved test is a **single clique** of $h$ omitted holes with all other holes isolated. The matching condition alone misses the influence of concentration, and the constants in (22) need a fixed degeneracy bound. The interpolation method in (17)–(20) can treat that clique as a single exceptional group without any core holes, paying $`2^{O(h)}`$ times a polynomial. Whether and how far polynomial mass extends past logarithmic $h$ is a separate question. No conclusion about ordinary search complexity or polynomial simulation of binary integer proofs by unary proofs follows here.

The star evidence is pinned at `6b1575c8f8a8ce26873200855845b037c828b8b2`, the cover identity at `de308456bff711bab572c0d6864f0d64bc7aabed` and the extremal estimate at `4ad056ccc7101944257672590eac1e3dcd082f11`. The final result revision includes the bounded-degeneracy proof and the full replay set.
