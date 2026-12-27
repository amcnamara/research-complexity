# Evidence for the six-edge test

[Proof and scope](proof.md) · [Lean](Returns.lean) · [finite tests](check.py) · [sprint](../../../../SPRINT.md)

## What was tested

The original prediction was that the two routes to a diagonal cell could enforce commutation, giving a slice of square sizes if skew seams and extra orbits could be excluded. Just counting walks does fail. Every black centre has twelve nonbacktracking walks of length three after the star checks, commuting or otherwise.

An intermediate construction used offsets $`0,1,2`$ modulo $`c\ge4`$. This works with a **designated** contact test. The two black vertices reached after one positive offset followed by the matching edge have phases $`i+1,i+2`$. A common white neighbour must have phase $`i+2`$ or $`i+3`$. The former is already the second vertex's matched neighbour in layer one. Thus existence of a common neighbour outside the two-ball detects exactly the desired return. The decoding uses $`H^{-2}V`$ in that version. Other pairings can collide, so this argument alone would not establish the simpler test on total layer size.

The [main proof](proof.md#1-transmitting-commutation-through-six-edges) separates all other coincidences by changing one offset to four. It uses a bit that does not depend on the choice of any boundary vertices, colours or degrees in the third layer. At $`c=12`$ the residues $`-4,8`$ can coincide. The one-cell commuting example then has eight third neighbours. No claim of an optimal alphabet or a least multiplier is intended.

The precise obstruction is to **joint realization**. All orders and all failures in the proof refer to one finite graph, and the equation has nonnegative coefficients. For a fixed alphabet the table is effective by enumerating rooted candidates with at most $`1+3+6+12=22`$ vertices, external degrees from zero to three, and testing the colour rules and layer count. Impossible candidate types may be ignored. This enumeration describes the filter, with no proposed test for realizability of an arbitrary vector.

## Checked implication and limits

From permutations extracted from the three edge classes, `Six.Frame.bit_iff` proves both directions between commutation and exactly nine distinct endpoints for every black root. The formal port indices $`0,1,2`$ have offsets $`0,1,4`$ and the relative phase tags are shifted up by four to use natural numbers. `not_adjacent` excludes an endpoint in the first layer. `lower` proves the lower bound. `stays`, `decoded_commute` and `count` verify phase preservation, commutation of the decoded actions and the number of pairs per phase-zero cell. The finite table computations use kernel reduction.

The explicit assumptions are a set of pair indices, three permutations with the first the identity, and a phase function with the stated offsets and $`c\ge13`$. The count uses finite pair indices. Recovering these data from the graph, interpreting the endpoint image as the third layer, matching the records, the inverse construction, the seam and clock arguments and the Presburger conclusions remain hand deductions here. The [prior Lean grid lemma](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/Grid.lean) starts after the mark and permutation hypotheses.

From the repository root, using Python 3.12 or later, Lean 4.19.0 and the built [Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b) in the local package cache, run

```sh
p=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-six
python3 -B "$p/check.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$p/Returns.lean"
)
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

Lean reports `[propext, Quot.sound]` for `stays` and `decoded_commute` and `[propext, Classical.choice, Quot.sound]` for the other four printed declarations.

## Finite replay

The Python check builds adjacency sets and performs breadth-first search. The histogram reader sees the colours of the centre and its neighbours, and whether the exact third layer has size nine. It has no access to the permutations used by the generator. The replay separates star failures, black bit failures at centres passing their stars, and black phase-zero corners.

| Test | Observation |
|---|---|
| $`c=13,14,99`$, sides $`1,2,3,4,5,11`$ | All 18 squares, 44,352 vertices in total, satisfy the slice. |
| Add an unmarked orbit to a valid square | 52 star failures, one corner. Without the multiplier check this extra orbit would pass. |
| Shift one horizontal seam by a row | Commutation persists. There are 26 star failures and one corner. |
| Disjoint squares of sides two and three | No failed tests and two corners. The empty graph has none. |
| Exchange two horizontal targets in one square of side 13 with $`c=13`$ | All 4,394 coloured induced two-balls preserved at their original centres. All degrees three. Ten black centres fail the bit. |
| Two pairs per phase, $`c=13`$ | All 16,384 normalized systems tested. Precisely four commute. The minimum layer size is at least nine in each system and the all-nine criterion agrees with commutation throughout. |

For the last test relabel the two pairs independently in each phase along the first twelve horizontal transitions so those transitions become identity on the two indices. This leaves two possibilities for the horizontal wrap and $`2^{13}`$ for the vertical transitions. This is exhaustive up to such relabelling, without asserting that all listed systems are nonisomorphic. The tests cover the square control and the new graph encoding. They do not rerun an arbitrary machine payload or constitute independent review.

## Prior comparisons

* [Garijo, Gitler, Márquez and Revuelta, Theorem 3.2](https://arxiv.org/pdf/math/0512332#page=14) relate locally grid graphs to contractions of hexagonal tilings, generally by a perfect matching. This is closely related geometry. Our input has no embedding or given directions. We use three offset classes to recover permutations from a graph and detect commutation by counting third neighbours, including on small periodic quotients. No classification theorem is needed.
* [Dawar and Kopczyński, Theorem 2.4](https://arxiv.org/pdf/1609.01789v4#page=4), [LMCS 2017](https://doi.org/10.23638/LMCS-13%284%3A6%292017), encode partial injective functions with unary predicates by degree-three first-order spectra under an affine size map. Their graph uses a path of two ports per function. Here each phase has only a matched pair and the target test is restricted to coloured stars, one bit and one linear count equation. [Rozantsev, Theorem 1.2.4](https://arxiv.org/pdf/2012.03938#page=7) concerns variable degree and radius and exact *support* of simple graph neighbourhoods.
* [Kari, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4), [journal](https://doi.org/10.1016/0012-365X%2895%2900120-L), supplies the floor differences. [Siefken, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=4), [journal](https://doi.org/10.1017/etds.2015.118), gives the two multipliers and telescoping. The finite version with signs, cuts and prescribed corner count comes directly from the earlier [square rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) and [clock](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). These ingredients and the machine schedule are prior work.
* [Adler, Köhler and Peng, Section 7.2, Lemma 7.12](https://arxiv.org/pdf/2304.03810v1#page=48) already use a union of restricted profiles in a relational signature. [REALIZE](https://github.com/amcnamara/research-complexity/blob/b3b4de5400fc87c1ace51c64e005729749f1720b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/clock.md) preserves the reviewed compiler's orders with uncoloured balls of a larger fixed radius and one exceptional type. Its horizontal transposition compares radii on that encoding. We change the encoding, use a fixed alphabet and sum over corner types. We do not assert uniqueness of the corner's full ball **type across witnesses**.
* [WIDTH at radius two](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md) and [its independent review](https://github.com/amcnamara/research-complexity/blob/b5d381bc729e2b9fc3b5ae061b3640adac6a6442/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-balls/review.md) include the entire induced second layer and true degrees. The failure proved here concerns the additional identification of length-three endpoints. [LOCAL, equations (1)–(2)](https://github.com/amcnamara/research-complexity/blob/c5870291674fc15d9f12895527fef6b53c4d7d6e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/contacts.md) use a different contact statistic in the ordinary two-variable language. In particular the present colours and exact shell test are resources of the histogram problem.

On 27 December 2026 I searched the shared program, history, semantic paper and academic indices and the web for neighbourhood realization, local grids, hexagonal tilings, finite spectra at bounded degree, commuting squares, profiles and Kari–Culik tiles. I checked both citation directions for the sources above using the indicated arXiv and available DOI keys, including `math/0512332`, `1609.01789`, `2012.03938`, `1410.1572`, `2304.03810` and the related conference paper `2008.05800`. I sampled long lists. The offline coverage included S2AG CS v2 dated 10 November 2026 (citing years from 2020), arXiv batch 316 with updates through 25 December and July 2026 Crossref links. Some identifiers, including the hexagonal-tiling preprint, lacked S2AG matches. I used the cited PDF versions for theorem numbering. Edition and forward citation coverage are incomplete. Priority remains open.
