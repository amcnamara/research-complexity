# Deciding unboundedly many starts of both signs

**Candidate theorem.** There is a total algorithm on ordinary two-variable first-order sentences $`\theta`$ with equality, simple undirected adjacency and one unary predicate naming the first point. It decides
```math
 \forall k\ge1\quad \exists\text{ a finite graph }G\quad
 \min\big(b_\theta(G),|G|-b_\theta(G)\big)\ge k ,
```
where $`b_\theta(G)`$ counts vertices whose singleton makes the sentence true. Both signs use the same graph at each count. Labels are invisible. There is a computable bound from the sentence on the first impossible count when finite.

**Effective consequence.** For the exact-size count $`\lceil\sqrt{\lceil\log_2(n+1)\rceil}\rceil`$ one can compile the sentence to a finite table followed by one constant answer, **including a computable starting size for that tail**. The tail is yes precisely in the unbounded case. On unary input the time is $`C(\theta)+O(n+1)`$ on a multitape machine, including setup, writing and the input scan, with $C$ total computable. This is a termination result with no realistic estimate on compilation cost.

## Proof path

1. [Finite feasibility](finite.md). For a given positive count, mark a true and a false evaluation per position. Points singled out by two views have names. Record truncated multiplicities, names, their letters, identifications and edges. Require reconstruction to give the actual table. Three pools of ordinary points and dedicated witnesses give a finite carrier bound, including when every point is exceptional. Feasibility at some size and at every sufficiently large size can differ. Neither one at a fixed count implies unboundedness.
2. [Choosing a compressible row](rows.md). Keeping positions in order and **all graph vertices** preserves a genuine homogeneous rule. Words of ordinary points are closed under subsequences. An entire incidence row to the named points gives finite extra data on ordered pairs of positions. By Higman's lemma the possible words avoid finitely many subsequences. Repeat the gaps where a greedy avoidance test makes no progress, then use finite Ramsey on synchronized repetition indices. Each possible word admits a realization in which one row is decoded by finitely many position colors and order. Mark up to two positions to retain a prescribed incidence. The original row may require many colors.
3. [Certificates and pruning](certificate.md). Guess a finite automaton for a common support of ordinary words and a color bound. Check on finite word tracks that **at every length** each supported word has an entire legal row and all required witnesses within the support or among named points. Require the same for a fresh ordinary witness to each remaining exceptional request. This prevents loss in any round of repeated deletion. The row argument proves that a certificate exists whenever the rule is realizable at every length. This positive search does not compute the forbidden set of an unknown language. Alternate with looking for the first finite failure.
4. [From rules to the original graph question](cutoff.md). There are finitely many rules. Compute the first failure for each negative rule and apply finite Ramsey to the largest of these lengths, taking at least one. A graph with sufficiently many starts gives a genuine homogeneous rule at that length, hence one working everywhere. This also supplies the bound needed by the earlier increasing fallback. It does not require the extension of a particular graph, or claim that an arbitrary guessed table is genuine.

## Boundary tests

* [Symmetric examples](updates.md) have a single genuine homogeneous rule working up through any prescribed $r$ and no graph working at $r+1$. There is no absolute finite prefix that works for all sentences.
* [The growth-rate comparison](rate.md) addresses the general threshold in the parent. For fixed polynomial-time unary $`f(n)=o(\log(n+1))`$, computing the eventual comparison threshold across sentences is equivalent to having a computable rate for that limit. One fixed such $f$ has no computable rate. The corresponding running-time limitation concerns the literal early exhaustive branch. Other algorithms are outside that lower-bound argument.
* [Checks and limitations](tests.md) include a concrete graph whose original row needs at least $m-1$ colors on $m$ positions, with replacements using three colors for a prescribed pair. There are also finite exercises in gap expansion, deletion, common role recovery and coordinate updates.

## Status and replay

This extends [the pinned exact-size result](../logic-proof-shorter/record.md) at `3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c`. [Dependencies and comparisons](sources.md) separate the classical word, Ramsey, finite-model and automata ingredients from the proposed argument. Priority and independent verification remain open. The result concerns the graph fragment under the proof and endpoint obligations. It gives no general bounded-invariance inspector or polynomial proof translation.

The next decision is independent review of the decision theorem, especially whether the use of one common support across different realizations is legitimate and whether marked incidence choices are covered at every length. A separate possible extension would replace one undirected pair bit by a fixed finite collection of pair relations, which changes the number of views needed for compatibility. No such extension is used here.

[Colors.lean](Colors.lean) checks the row lemma conditional on the explicit well-quasi-order and Ramsey statements. [Update.lean](Update.lean) checks the coordinate operation, vector coverage, a counting inequality and the rate implication. Lean 4.19.0 with warnings as errors reported no axioms for `writeOne`, `propext` and `Quot.sound` for `greedy`, `progress`, `thin` and `rate`, and additionally `Classical.choice` for `basis`, `pump`, `rowBound`, `allVectors` and `lower`. I also replayed the parent's three files at the stated revision. The logical encoding, rule realization, automaton validation, termination, syntax of the graph examples and machine costs use hand proofs. The scripts exercise specific constructions only.

Run from the repository root with the pinned Lean toolchain.

```sh
set -e
t=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
d=$t/logic-proof-unbounded
rev=3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c
for f in Projection Assembly Uniform
do
  git show "$rev:$t/logic-proof-shorter/$f.lean" |
    (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 --stdin)
done
for f in Colors Update
do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 "../$d/$f.lean")
done
python3 -B "$d/checks.py"
python3 -B "$d/fixtures.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

Intermediate revisions preserve the [decision argument](https://github.com/amcnamara/research-complexity/commit/f96c03c5cd4232b4517f39b50ea357b567809e72), [formal row lemma](https://github.com/amcnamara/research-complexity/commit/f132525f9871fbce74ef0896537a86a13f6087c0), [startup boundary](https://github.com/amcnamara/research-complexity/commit/94f0311ab4d66ce1925259521ee5e3fed0e655d3) and [adverse tests](https://github.com/amcnamara/research-complexity/commit/578438209bbc18e16de8b783048fad89e5601b78).
