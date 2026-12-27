# Checks, dependencies and comparison

CLOCK · [result](result.md) · [pole](pole.md) · [rings](rings.md)

## Reproduction

Run in the checkout with assertions enabled. I used Python 3.14.0, the pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
here=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-polyhedral
export ELAN_TOOLCHAIN="$(cat lean/lean-toolchain)"
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d \
    -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "$here/Balance.lean"
python3 -B "$here/pole.py"
python3 -B "$here/square.py"
python3 -B "$here/read.py"
node graph/github_math.cjs "$here"/*.md
```

## What was tested

**Finite certificate.** I generated trial replacements by successive expansions of a triangle and tested partitions from the entry vertices and candidate starts. [pole.py](pole.py) gives the successful expansion trace directly, making the verification independent of the search. It checks all three entry cases and twelve voting seeds. The terminal distance-layer sizes in port order are

```math
 \begin{aligned}
 &(1,2,3,3,3,4,5,2),\\[0pt]
 &(1,2,3,2,3,3,3,4,2),\\[0pt]
 &(1,2,2,4,5,4,2,3).
 \end{aligned}
```

The last template block always includes an implicit exterior. It can never be selected as a query block. The specified seeds reach 23 singleton blocks and an empty template remainder in eight to thirteen rounds. This is the finite computation used in the proof. The augmented graph on 24 vertices also passed all 301 deletion choices of size at most two. No minimality is inferred from the search.

**Plane realization.** [square.py](square.py) uses a reduced alphabet consisting of the sheet bit and three signs. With $d=3$ it builds both sheets including the corner joins, calculates rotations through the substitutions and checks Euler equality with [the earlier certificate verifier](../logic-clock-planar/certificate.py). It tests the core by deleting each set of at most two vertices. For the full graphs it checks connectivity and absence of an articulation vertex both on the original and after each possible single deletion, using a depth-first low-point calculation. This covers all pairs.

| Side | Core vertices | Physical vertices | Faces | Entry reads checked | Eligible positions read |
|---|---:|---:|---:|---:|---:|
| 1 | 24 | 552 | 278 | 72 | 276 |
| 2 | 96 | 2,208 | 1,106 | 288 | 1,104 |
| 3 | 216 | 4,968 | 2,486 | — | — |

For those reads the required seed is supplied to the individual template operation and its returned tuple is compared with the known tuple after shuffling. Additional tests try every possible voting seed on one chosen vertex per ring.

**Unlabelled read.** [read.py](read.py) tries the disjunction of possible seeds and entry roles on the uncoloured graph. It checks directed ring closure, word synchronization, interval matching, the seam, moves and signs. Its caches reuse repeated readings. In the one-site-per-sheet graph it tests **every** first point and compares the entire success set with the predicted 276 vertices. It also tests a side-two corner. For the negative controls it changes the port assignments so that a ring word is all zero while preserving a planar rotation, and switches both missing bundles at a single corner between two pairs of side-two sheets. Both marked corners fail. The four-sheet core of 192 vertices still passes the deletion test. There is no claim of planarity for that switched graph. This is a local test of the seam, with no assertion that the seam condition is necessary under all the other hypotheses.

The finite graph drivers exercise the structural rules. They use neither the arbitrary machine alphabet nor a parser for an expanded sentence. The payload and the two-variable compilation are mathematical arguments.

**Formal scope.** [Balance.lean](Balance.lean) proves impossibility of crossing from the four boundary inequalities and the two size-three equations. It checks the small-shore inference, saturation in terms of the uncovered vertices and missed positions, and the final size calculation. The `#print axioms` results for `noCross` and `shores` list `propext` and `Quot.sound`. The result for `saturation` also lists `Classical.choice`. The result for `price` lists only `propext`. The graph interpretation of the equations, the substitution theorem, the finite refinement trace, ring and border interpretation, and the machine and inspector implications remain outside this Lean proof.

## Which inputs carry over

* [CLOCK planar](../logic-clock-planar/result.md) at `281dbaf0d35b63a0b35bc3067aa9bd47467dbbdc` supplies the contracted planar obstruction, sign rule, [rotation verifier](../logic-clock-planar/inspection.md) and fixed-sentence argument. Its physical caps fail the present requirement.
* [SYMMETRY two exits](../logic-symmetry-bipartite/units.md) at `b512c71b739c14cd378044118aa6933728576eec` handles the bipartite parity constraint. Any private detour with two edges leaving still contradicts the cut bound here. The new pole uses triangles and has no bipartite guarantee.
* [CLOCK connected](../logic-clock-connected/squares.md) at `f7531c6fe49f247d65cfa2838e578a4c18265f39` supplies the coordinate and history rules. [SYNTH](../logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) at `1c40eff9c4cafd828760b547b0fee358d5b69715` supplies the counted timer with simultaneous relays.
* [A prior repository construction](../../../../../../../../branches/cubic-sat-witnesses-in-long-planar-tubes.md#replacing-a-clause-while-retaining-three-connections) at `956d99050bf7caac34831782a8f2c2a006a9749d` already gives the three-connection substitution argument for the cube and a plane cubic host. Here the task also requires readable roles, exact half and synchronized boundaries.

## Literature and priority

* [Traub, Approximation Algorithms for Connectivity Augmentation Problems, Lemma 2.3](https://www.or.uni-bonn.de/lectures/ws22/selected_topics_ws22/notes1.pdf#page=4) gives the laminar representation for odd edge-connectivity. The four-region calculation specializes the familiar cut argument to equal-size induced copies.
* [Krebs and Verbitsky, equation (1)](https://arxiv.org/pdf/1407.3175#page=8) uses multisets of neighbor colours in colour refinement. The finite splits here ask only for presence of neighbors in selected unary sets. In particular the exterior is deliberately withheld as a query block.
* [Dawar and Kopczyński, Theorem 6.4](https://arxiv.org/pdf/1609.01789v4#page=18) addresses planar degree reduction using unary labels and orders of incidences. It leaves the three-vertex connectivity, two-name navigation and exact vote budget to be justified. [Esperet and Lévêque, Section 3.2](https://arxiv.org/pdf/2102.04133#page=4) recalls the rotation-system calculation used in recognition.
* [Chen, Müller and Yokoyama, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) recalls the fixed-parameter criterion for exact blank halting. The present reverse implication applies to any polynomial for a single fixed sentence, with no effective degree assumed.

I searched the program and local indexes, academic titles, citations and available references, and primary texts for cubic vertex replacement, polyhedral connectivity, odd cuts, refinement, two-variable spectra and timing. The local vectors were stale, so local retrieval was lexical. Sampled citation seeds included `1609.01789`, `2401.10856`, `10.1007/bf03167346`, `1502.01255`, `2102.04133` and `2211.06121`. The index used the November 2026 S2AG CS snapshot with citing years from 2020, arXiv release 316 and July 2026 Crossref links. Several local reference lists were empty. Priority remains open.
