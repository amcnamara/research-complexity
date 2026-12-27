# Unbounded numbers of starts on connected graphs

**PROOF · Candidate theorem.** There is a total algorithm on ordinary two-variable first-order sentences $`\theta`$ over equality, simple undirected adjacency and one unary predicate $F$ that decides
```math
 \forall k\ge1\ \exists\text{ a finite connected graph }G\quad
 \min(b_\theta(G),|G|-b_\theta(G))\ge k.
```
Here $`b_\theta(G)`$ counts vertices whose singleton interpretation of $F$ makes the sentence true. Both signs use the same graph. The graph may vary with $k$. The algorithm also computes a bound on the first impossible count when there is one.

**Exact sizes.** At size $n$ use the count
```math
 k(n)=\left\lceil\sqrt{\left\lceil\log_2(n+1)\right\rceil}\right\rceil .
```
The set of positive sizes admitting both counts has an effective finite prefix and one constant tail. The tail is yes exactly in the unbounded case. [The compiler](decision.md#an-effective-constant-tail) computes the threshold and every prefix bit. Its time together with unary writing and evaluation is $`C(\theta)+O(n+1)`$ on a deterministic multitape machine, with total computable startup. No elementary or practically small compilation cost is claimed.

**Witnesses.** In the unbounded case, at every count $k$ and every size at least [the explicit bound](construction.md#sufficiency-and-sizes) $`H(k)`$, one can achieve diameter at most $`48d+28`$, where $d$ is quantifier depth. Some examples of depth $d$ require diameter at least $d$. This gives a [second way to certify the positive case](diameter.md#another-positive-search).

## Proof and failure tests

1. [One connected realization](construction.md). Name points singled out by pairs of views. An ordinary word allowing a positive ordinary edge can connect all its copies using a partner in a different group. Every other ordinary copy must be attached to a named point. A bridge through one such copy must exhibit both incidences on the same row. This gives a finite size bound, including when the support is empty, and padding at every sufficiently large size when it is nonempty.
2. [Connectivity over all lengths](decision.md). At distance greater than twice the depth from the selected roots, every vertex has the same joint word. Projection therefore brings the graph of named points and active words within bounded distance of the roots. Cuts on roots take two binary position tracks. One regular language supplies ordinary witnesses and bounded descriptions of entire rows preserve two incidences at once. Finite validation and a separate search for failed counts give termination.
3. [Selecting short connections](diameter.md). After Ramsey selection and re-pairing, roots are either close across signs or partition into separated cliques in the distance test. Shortest paths leaving those cliques meet the same active far word after projection. This bounds witness diameter independently of the count.
4. [Adverse cases](tests.md). Disjoint stars pass one rule at every count but joining stars necessarily changes a selected answer. On a different, connected eight-vertex example, separate legal positive incidences are incompatible at one word. A further test combines incomparable ordinary supports into one connected graph of 3,339 vertices, recovering every table entry.

## Status and reproduction

This extends [the unrestricted graph result](../logic-proof-unbounded/record.md) at `18edf5fefcd33bd04bb31260074106a2c962e965`, which uses [the earlier projection and assembly](../logic-proof-shorter/record.md) at `3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c`. [External comparisons](sources.md) include fixed-description connected model counting. Independent review and priority remain open.

[Radius.lean](Radius.lean) checks the far-word, projection, radius and cut lemmas with the [explicit assumptions](decision.md#formal-scope). [Wiring.lean](Wiring.lean) checks that connected links give connected assemblies given the three-group incidences, using only `propext`. The two scripts are finite controls. The previous `Projection.lean`, `Assembly.lean` and `Colors.lean` also passed replay at the indicated revisions. Formula semantics, the hereditary selection and automata instantiations, the full construction, quantitative diameter result and resource estimates rely on the written proofs. There is no machine verification of the complete decider.

From the repository root, using Lean 4.19.0 and standard Python, run

```sh
ticket=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-connected
python3 -B "$ticket/controls.py"
python3 -B "$ticket/diameter.py"
node graph/github_math.cjs "$ticket"/*.md
(
  cd lean || exit 1
  for file in "../$ticket"/{Radius,Wiring}.lean "../$ticket"/../logic-proof-shorter/{Projection,Assembly}.lean "../$ticket"/../logic-proof-unbounded/Colors.lean
  do
    "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 "$file" || exit 1
  done
)
```

## Decision for the investigation

This resolves the connected variant at the level of a proof candidate under the proof and symmetry questions. It leaves open the simulation of general order queries and the translation of arbitrary proof producers. The next decision is independent review of the simultaneous-row and distance arguments, particularly when a word becomes active only after taking a union. A distinct structural test would impose connectivity after deletion of any single vertex. The present construction may place every connection through a single named point, and deleting it invalidates both the bridge test and the choice of nearby roots. No such robustness assertion is used here.
