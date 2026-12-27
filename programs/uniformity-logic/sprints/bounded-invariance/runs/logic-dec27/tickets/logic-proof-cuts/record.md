# Unbounded starts on graphs surviving two vertex deletions

**PROOF · Candidate theorem.** Yes to both questions. For ordinary two-variable first-order logic with equality, simple undirected adjacency and a singleton first point, there is a total algorithm deciding whether for every positive $k$ one graph of order at least four, connected after every deletion of at most two vertices, gives at least $k$ true and $k$ false starts. Graphs may vary with $k$. The singleton evaluations all precede the deletions. There are no other labels, degree bounds or planarity constraints.

More generally the algorithm takes a fixed deletion budget $h$ and minimum order $`h+2`$. It computes a bound on the first impossible count when one exists. At
```math
 k(n)=\left\lceil\sqrt{\left\lceil\log_2(n+1)\right\rceil}\right\rceil
```
the exact-size language has a computable finite prefix and constant tail. The tail is yes precisely in the unbounded case. The cost is $`C(\theta,h)+O(n+1)`$ on a deterministic multitape machine with total computable compilation, table writing and unary writing included. Large finite searches are part of that startup. The proof does not supply a similar bound when $h$ grows with $n$.

## Argument

1. [Reconstruction](finite.md). Test cuts only on the named points of the graph of links. Give each ordinary link witness $`h+1`$ copies. Every row that cannot attach to another ordinary word needs $`h+1`$ distinct positive named incidences. Redundancy protects ordinary copies. It cannot protect a lost named point, which is why the named cuts are tested explicitly.
2. [Surviving distances](decision.md#boundedly-many-words-far-from-the-surviving-starts). The old single far word fails after one deletion. At each depth there are still boundedly many joint words far from surviving roots. The new information is a vector of incidences to the deleted vertices and the sets of earlier far words among surviving neighbors and distinct nonneighbors. Compressing walks in each realization bounds the distance to surviving roots in the common graph of links.
3. [Certificates](decision.md#one-certificate-for-all-large-counts). Require a common support with bounded descriptions of rows only at lengths with $`2k\gt h`$. Every cut then leaves a root. Short walks and cuts on the surviving roots are finite word tests. The degree requirement survives automatically when taking an actual row of an inactive word. Only the two incidences of a bridge need simultaneous prescriptions. [Finite negative search and compilation](decision.md#decision-and-exact-sizes) give the effective tail.
4. [Failure tests](tests.md). Surviving one deletion can give a different unboundedness answer from surviving two. A cycle construction gives unbounded counts of both signs under one deletion while truth forces degree two. Another graph shows why three positions need not name both endpoints of a desired bridge.

## Verification

[Profiles.lean](Profiles.lean) checks `Profiles.transfer` and `Profiles.profiles`. The hypothesis `Cut` gives an enumeration of the deleted vertices, looplessness and the distance inequality on surviving edges. The label update assumes that each new word is determined by the old word and all existential tests of two old labels, equality and the edge bit. The proof matches witnesses including deleted targets and produces a code determining the far labels. With $`I`$ indexing the removed points, `Code I 0` has one value. The next code adds a Boolean function on $I$ and one on pairs of an old code and a Boolean. Counting this finite type gives the displayed recurrence in the proof, by hand. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for both lemmas.

The FO syntax instantiation, cardinalities, walk and cut lifting, row compression, automata validation, termination and cost analysis are written arguments. [Finite controls](checks.py) cover small cuts and the adverse examples. Neither the full theorem nor priority has independent confirmation.

Replay from the repository root.

```sh
ticket=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-cuts
python3 -B "$ticket/checks.py"
node graph/github_math.cjs "$ticket"/*.md
(
  cd lean || exit 1
  "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 "../$ticket/Profiles.lean"
)
```

## Comparison and next decision

This continues my [connected case](../logic-proof-connected/record.md) at `2595f70800bd34503f604faee52d52c7a72068ef` and uses the [hereditary row proof](../logic-proof-unbounded/rows.md) at `18edf5fefcd33bd04bb31260074106a2c962e965`. The earlier [root cut criterion](../logic-proof-connected/Radius.lean) and [assembly by groups](../logic-proof-connected/Wiring.lean) apply to survivors with the new coverage bound and redundant witnesses. The [standard word and Ramsey inputs](../logic-proof-unbounded/sources.md) are unchanged.

Schirrmacher, Siebertz and Vigny, [ACM TOCL 2023, pp. 30:3 and 30:9, Theorem 3.13](https://alexandre-vigny.github.io/Papers/FO-Conn_Schirrmacher-Siebertz-Vigny_TOCL-2023.pdf#page=3) ([preprint](https://arxiv.org/abs/2107.05928), [journal](https://doi.org/10.1145/3595922)), study predicates for connectivity after deleting specified vertices and their expressive hierarchy. Here connectivity is an external condition on models. The input sentence has no such predicate. Malhotra, Bizzaro and Serafini, [v5, Theorem 6](https://arxiv.org/pdf/2308.11738v5#page=29) ([journal](https://doi.org/10.1016/j.artint.2025.104310)), obtain polynomial time in domain size for weighted model counting with an ordinary connectivity axiom on a fixed counting sentence. That bound leaves open both adversarial deletions and the growing list of simultaneous singleton views here.

Searched program and history records with semantic expansion, academic titles, references and citations under both arXiv and journal identifiers, and current primary sources on 27 December 2026 UTC. Queries included two-variable logic, vertex cuts, biconnectivity, triconnectivity and connected model counting. Local coverage was S2AG CS v2 from 10 November 2026 with citing years since 2020, arXiv release 316 updated through 25 December and July 2026 Crossref links. Some vectors were stale and the CSL 2022 proceedings DOI did not resolve to a local citation seed. I used the editions linked for locators without checking all editions for identity. No direct all-count result with these restrictions surfaced. Priority remains open.

For review, check coverage under deletion of selected starts and the preservation of incidence multiplicities in the union of supports. This gives a restricted algorithm under the proof and symmetry questions. It does not translate arbitrary proof producers or simulate the full order-based inspector. A distinct next test is to require both the graph and its complement to survive the same deletion budget. The reconstruction would have to preserve short connections for both edge bits, while the present cross-group rule always gives preference to positive links.
