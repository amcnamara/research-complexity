# SUM decision on visible recombinations

**Open for unrestricted size.** A shared sum preserves every crossed tie through every fixed winning context. Both crosses can lose extremality, even if all four were vertices at that sum and both diagonals reach the output uniquely. Retire the inference from the distinct pair residues of the visible words to the visibility of all crossed terms.

The model is the [parity sprint](../../../../SPRINT.md) at `c691460ccd4b460f8770211cf61912e67aab2ca0`, obligation [signed](../../../../../../OBLIGATIONS.md). A single DAG per length must work for all signed integer prices, with equality modulo two including ties. Count $s$ physical binary additions and maxima in total, with $M$ maxima. Only zero and coordinate inputs are available. There is no bound on repetition, depth, reuse or a lattice summand. All arguments are deterministic. No algorithmic transfer or compiler premise is used.

| Observation at a common price | Result | Remaining limitation |
|---|---|---|
| [A fixed marked occurrence](crossing.md) | All four substitutions still maximize. In two bits, all 64 triples through a repeated sum tie, and only the two original extremes survive as vertices through that branch. | Tied terms can have forbidden residues. |
| [One selection for each of the winning words](pieces.md) | Put $m$ equal to the largest matching between a marked input of a physical sum and the rest of the output modulo two, with a floor of one. The $L$ selected labels satisfy $`L\le(s+1)(2s+1)m^2`$. | Direct child pairs alone omit the outside contributions. |
| [No common summand in the two inputs](triangles.md) | A terminal addition still admits a matching of $`2^{n-1}`$ pairs with all off-diagonal terms hidden. The cost over any supplied graph is $`O(s+n)`$. | The supplied graph remains charged. Another selection can avoid this particular matching. |
| [Joint records of all wire residues](profiles.md) | Every $L$-word tie requires at least $`1+\binom L2`$ records. In any one selection, at most $`L-1`$ pairs agree everywhere up to the pair change. | Records include inactive wires. Even padding can force these conflicts at actual sums and create many records per word. |
| Pairwise adjacent vertices of the actual output | A family of $L$ such vertices costs at least $`L-1`$ maxima, by the argument below. | Adding twice the sum of the existing gate polytopes destroys all triangles at an extra cost of at most $`2s`$. |

## What an actual edge guarantees

**Claim.** In the polytope of the given positive computation, any clique in the edge graph has at most $`M+1`$ vertices. This applies even with interior terms, coincident derivations and arbitrary edge lengths. It needs no distinct-residue hypothesis.

Choose one derivation of each clique vertex by strict exposure, using the same winning slope on every reached occurrence of a wire. At each wire $g$ consider just the chosen vertices whose derivations reach it. For such a vertex $i$, write $`v_i=a_i+c_i`$, marking one occurrence of $g$ contributing $`a_i`$. The context $`c_i`$ includes all remaining occurrences. At a price exposing precisely the edge $`[v_i,v_j]`$, both derivations maximize. Thus $`a_i+c_j`$ lies on that segment, by the [substitution rule](crossing.md#what-a-fixed-consumer-guarantees).

If $`a_i=a_j`$ for two distinct vertices, take a third reached vertex $k$. The point $`a_i+c_k=a_j+c_k`$ lies on both edges to $k$. Their intersection is $`\{v_k\}`$, so $`a_i=a_k`$. Consequently on each wire the contributions to the reached clique vertices are either **constant or injective**. This uses the same representatives for every edge.

For $`L\ge2`$ the output varies. Start there and retain varying physical gates by the following rules, with variation always measured on the original reached sets.

1. At a varying addition at least one child varies, since every reached vertex uses both. Keep one varying child and a single edge to it. Every vertex using the parent uses this child.
2. At a varying maximum keep every used input slot. If the child varies, point to it. If the child is constant, its slot can serve only one clique vertex, since the maximum's selected contribution equals the child's and the maximum is injective. Point directly to that vertex as a terminal.

A varying gate is never a leaf. The rules choose at most one outgoing edge at an addition and at most two at a maximum, once per retained gate. Each clique vertex follows a decreasing topological path to a terminal bearing its name. With $r$ retained gates there are at least $`r-1`$ destinations for nonroot gates and $L$ distinct terminals. There are at most $`r+M`$ outgoing slots, proving the claim. The case of one vertex is immediate.

Applied to the exact correlation hull, every pair is exposed by the negative product of the two Hamming distances, so the estimate would require $`2^n-1`$ maxima. For the parity problem, the [linear padding test](profiles.md#turning-the-obstruction-into-one-at-physical-sums) rules out demanding even three pairwise adjacent vertices in every supplied output. Selecting a different representative per incident edge invalidates the common intersection argument.

## Decision and reopening condition

The direct four-way test, repair by cancelling a common terminal summand, and repair by a common clique of representatives are decided negatively in the supplied graph. They do not rule out redesign. The [missing implication](pieces.md#unrestricted-gap-and-falsification-test) is a simultaneous choice at zero, possibly after a proved polynomial-cost normalization, with $`m\le 2^{(\log_2(s+2))^{O(1)}}`$. It would give the requested size exclusion by the displayed word bound. That estimate also follows trivially from a stretched exponential size lower bound itself. The useful question is which structural operation forces it without presupposing that bound.

A test for a different argument is whether it can charge a matching that remains large for **all** simultaneous choices after regrouping. In particular it must distinguish the triangular example from a genuinely unavoidable matching. Both its added factors have no nonpoint constant-residue lattice summand, yet the parity of their combined contribution vanishes globally. No inference here rules out a polynomial circuit, proves a bound for signed scalar graphs, or extends to arbitrary pairs of real lifts.

## Verification

The locked publication sequence fixes [the first counterexamples](crossing.md) at `80e3285b4a97406211ec01f80d4da1361720497b`, [joint profiles](profiles.md) at `241d8565a59f7f558ec8b75899b3de11ee32e1ff` and [the decomposition](pieces.md) with [the stronger padding test](triangles.md) at `e1c5a78adfed443a94ac432b6fb88cd694d21be6`. The linked files distinguish hand proofs from finite checks.

[Edges.lean](Edges.lean) proves `constantOrInjective` from crossed membership and the intersection of distinct incident edges. It proves `budget` from the ranked descent, costs and incoming destinations. The translation from physical gates to these premises is the hand proof above. Neither declaration uses axioms beyond `propext`, `Classical.choice` and `Quot.sound`. Replay the full set from the repository root.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum
for test in controls profiles triangles; do
  python3 -B "$d/$test.py" || exit 1
done
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for proof in Cross Profiles Pieces Triangles Edges; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$proof.lean" || exit 1
  done
)
```

## Attribution and open priority

* [Jukna, TR16-123, Theorems A and B](https://eccc.weizmann.ac.il/report/2016/123/download/) and [the inside-set argument](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html) use conditions on the full ambient generated set. [Hertrich and Stargalla, v2, Lemmas 3.4–3.5 and Corollary 3.6](https://arxiv.org/pdf/2607.11540v2#page=11) study traces and a decomposition by a polytope measure in an exact model admitting positive scalars. Here the incidences are marked at physical slots, and the count on selected residues allows other generated terms, including hidden crosses. No result in either source is refuted.
* The monochromatic cut argument is classical, as detailed in [the forest proof](profiles.md#checks-and-comparison). The application here identifies the cut using the first varying wire of the joint records. The [earlier face-count review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `c691460ccd4b460f8770211cf61912e67aab2ca0` explains the limitations of counting faces or comparison records alone.
* The clique parameter has precedent in Bondarenko's direct type comparison model, discussed by [Maksimenko, 2020, p. 72](https://doi.org/10.18255/1818-1015-2020-1-72-85). That precedent concerns a restricted linear decision tree. The proof above directly counts physical maximum gates of a positive DAG. It makes no claim that evaluating the DAG yields a tree of that type.
* The comparison used published program evidence and public semantic searches on tropical circuits, Sidon sets, Minkowski decompositions, neighboring vertices and rainbow cycles. The local academic snapshot was arXiv 316 with changes through 29 December 2026, S2AG CS from 10 November and Crossref links through July. Sampled references and citations included the [Jukna DOI](https://doi.org/10.1137/16M1064738), both identifiers of [Jukna and Seiwert](https://arxiv.org/abs/2012.12831), the [rainbow-cycle paper](https://doi.org/10.1007/s00373-019-02102-6), [Bérczi and Schwarcz](https://arxiv.org/abs/2012.05037) and [Hertrich and Loho](https://arxiv.org/abs/2411.03006). The local lookup returned no references for the Jukna DOI and did not resolve the Maksimenko DOI. The ECCC locators refer to the report. Journal numbering, later versions, unindexed literature and possible prior clique arguments remain coverage gaps. All results here are author evidence. Independent review and priority are open.
