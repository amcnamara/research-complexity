# Can the wall endpoints be chosen consistently?

**No in general, even with unit jumps on every wall.** The [size question](../../../../SPRINT.md) is **open**. These are author results for [faces](../../../../../../OBLIGATIONS.md), with no independent verdict on this ticket.

Use one positive graph with unrestricted sharing, repetition, depth and redesign, evaluated exactly at all signed integer prices including ties. Count each physical gate once. Write $g$ for the number of binary maxima, $s$ for total gates, $`N=2^n`$, $`C_n`$ for the correlation hull and $`P=C_n+2Q`$ for the output polytope with arbitrary lattice $Q$. The [published opening review](../po-check/review.md) at `fa5149578d1f18f94ada7b12e0df746e70ce41e9` confirms this characterization in its stated scope. It does not review these deductions. No compiler, uniformity or external complexity premise is used.

## What survives

| Test | Finding | Evidence |
|---|---|---|
| Integral loop | The three odd jumps sum to minus the sum of all internal even jumps. Equal lengths only force the internal total to vanish. Endpoint consistency needs separate equalities at each word. | [Equation (1) and sharp conflicts](loops.md), `40d12e06629791bd3d170fb2f43b9eeea364ee46` |
| Physical cost | Any $L$ pairwise adjacent actual output vertices require at least $L-1$ physical maxima. Consequently a simultaneous assignment on every wall would cost at least $N-1$. | [Substitution and counting](slices.md#1-a-clique-of-actual-output-vertices), `a3a5a482db943b07882616ae3289764caa3d4c33` |
| Internal directions | With $`m_x`$ distinct internal lines at $x$, the number of words with $`m_x\le m`$ is $`O(n(g+1)\sqrt{m+1})`$. Polynomial size would require $`4^n/\mathrm{poly}(n)`$ internal lines at almost every word. | [Rank and simultaneous levels](slices.md#3-a-grid-of-simultaneous-price-tests), same revision |
| Tested prices | Even the incidence of splits on all sufficiently small perturbations of bounded integral square tests can be forced by polynomial even padding. This includes $t$ simultaneous rows with $`n\ge2(t+1)^2`$ and exponential grid height. | [Precise scope of the control](padding.md), `49334c191903baf1ca08f16983eb9717dba7639a` |
| One crossing per wall | A single selection uses $`O(n^3(m+1))`$ representatives per word if every $`m_x\le m`$. Nested restrictions allow word-specific bounds. Even linear box padding can instead give exponentially many available representatives per wall. | [Endpoint lists](choices.md) and [box control](loops.md#cheap-splitting-on-every-actual-wall) |
| No compatible triple | This requires at least $`N(N-2)/4`$ distinct internal directions altogether. Segments within two equal classes attain equality. For a zonotope, a triple is compatible exactly when its plane contains no generator. | [Sharp direction count and projection test](triangles.md) |
| Matching | A linear-size bipartite matching example forces exponentially many **chosen** representatives per word at unit wall lengths. All cross pairs have distinct residues and all triples across distinct branches are exposed. Missing within-branch pairs prevent a transfer. | [Matching join](triangles.md#a-matching-control-with-exponential-splitting-at-every-word) |

## Decision and first unpaid implication

Retire the compulsory endpoint argument, the charge for the number of available slopes, and the charge for merely witnessing the local grid splits. The sharp examples decide those tests early. The matching control also rules out charging separately for each **forced** representative even when all but an inverse-polynomial fraction of pairs have distinct cross-pair requests. It leaves the complete correlation requirement in force.

One precise sufficient implication would use a cover of all required pairs by sets of words having simultaneous actual representatives **within each set**. Count memberships at a word, including repetitions that use the same endpoint in different sets. Let $`\kappa(P)`$ minimize the peak membership. The clique bound gives

```math
                           N-1\le g\,\kappa(P).
```

Indeed a set containing $x$ covers at most $g$ of its neighbors. A bound $`\kappa(P)\le(n+s)^c`$ for an absolute $c$ on every valid graph, or for some valid graph of polynomially related cost after redesign, would imply exponential size. Even a quasipolynomial right side with fixed log exponent would imply a stretched exponential. **No such upper bound is proved.** The two-class addition forces $`\kappa(P)=N-1`$ and even defeats the search for a triangle by faces and projections alone. The direction count alone gives no corresponding lower bound on the physical cost. Small endpoint lists do not bound how many separate groups are needed to use those endpoints.

A concrete falsification test for the proposed cover bound on supplied graphs is an inexpensive addition that blocks every triple on the actual correlation walls, even after arbitrary further addition. The balanced zonotope has the blocking property, but comes with an exponential list of directions. A successor should test whether a shared positive description can sustain the **whole-wall sign constraints** of those segment reversals, or whether one can bound that obstruction after removing common even contributions. Counting active incidences near prescribed centers cannot decide this. This is a reopening condition, with no claim of a size bound for general graphs, signed affine computation or pairs of real lifts.

## Checks and limits

* [Loop.lean](Loop.lean), [Clique.lean](Clique.lean) and [Padding.lean](Padding.lean) have the coverage specified in their respective notes. [Triangles.lean](Triangles.lean) checks the unmarked graph count by maximum degree, the three-bit parity rule and the score inequalities for a unique pair sum. The fifteen axiom reports across the four files use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The passage from the price geometry to those premises, the circuit accounting outside the stated lemmas, and the nested covering argument are hand proofs.
* [comparisons.py](comparisons.py) checks 33,864 side masks on three to six vertices, matching joins with 8, 24 and 80 vertices and the nested 120-pair test. The matching check uses the specified paths, verifies each incidence and each prescribed pair exposure by support containment, and checks cross residues and the same-branch decomposition by coordinate counts. The path classification is proved in the note. [loops.py](loops.py), [slices.py](slices.py) and [padding.py](padding.py) have separate finite coverage. These are exact controls, outside any claim of exhaustive circuit verification.

Replay from the repository root.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue
for f in loops slices padding comparisons
do
  python3 -B "$d/$f.py" || exit 1
done
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Loop Clique Padding Triangles
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

## Attribution and open priority

The notes identify the prior contraction, triangle, low-degree support, squared restriction, Sidon and tropical rational arguments. The matching graph itself comes from [paired-columns](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/blocks.md) at `c691460ccd4b460f8770211cf61912e67aab2ca0`. The addition, complete incident splitting test and cost calculation are deductions here. For the extremal step see [Mantel's theorem in Zhao, Section 1.1](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf#page=29). [Hrubeš and Yehudayoff, Theorems 1 and 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.9/LIPIcs.CCC.2021.9.pdf#page=2) ([journal](https://doi.org/10.1007/s11856-023-2510-z)) use shadow complexity, with transparency for their monotone circuit bound. The actual-vertex lemma uses pairwise adjacency in the original polytope and allows hidden terms. It does not need a projection displaying the entire formal support.

Comparison included published program records, cumulative and semantic searches, the offline academic graph, and external primary texts. Search terms included summands, normal fans, neighborliness, triangular deformations, zonotopes, separated and Sidon subsets, monotone circuits and tropical rational functions. The legacy local index warned of staleness. The academic snapshot reported arXiv 316 with additions through 29 December 2026, S2AG CS through 10 November and Crossref links from July. Reference and citation checks included the cut, diameter, separated-set, Sidon, shadow and tropical comparisons where indexed. The diameter preprint and DOI lacked an S2AG link locally. The conference shadow DOI did not resolve there, but the journal DOI did. Several older records returned no references. No complete supersession, priority or independent correctness review is claimed.
