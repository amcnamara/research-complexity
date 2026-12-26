# Evidence, scope and replay

**Candidate for independent review.** The [bias and section argument](result.md) is a hand proof. The [inverse for one ballot](recovery.md) and [separator projections and capacity bound](packing.md) are separate deductions. The separator lower bound needs no ballot decomposition. The inverse needs no hardness premise.

## Reproduction

Run from the research checkout with its sibling math checkout. Both Python programs require assertions. The Lean files use the pinned mathlib only.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins"
python3 -B "$ev/profiles.py"
python3 -B "$ev/sections.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  for file in "$ev/"*.lean
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$file"
  done
)
node --test graph/test_markdown_math.cjs
```

**Lean 4.19.0.** The 13 printed theorems report only subsets of `propext`, `Classical.choice` and `Quot.sound`.

* [Recover.lean](Recover.lean) covers polynomial cancellation and uniqueness given the mean, derivative, endpoints and degree conditions. Its [tests](profiles.py) and the adverse seven-bit example are detailed in [the recovery note](recovery.md#checks-and-related-work).
* [Sections.lean](Sections.lean) proves `threshold` and `mass` for the good pivotal events. Use as sample space the tree assignment, sampled edge and full graph. Use the domain of simple undirected graphs and the two relations obtained by deleting or adding the chosen edge. The integers in `threshold` may be taken as $`a=\lfloor w/67\rfloor`$ and $`b=\lfloor w-w/2048\rfloor`$. The weight bound is for the event “preservation implies separation.” This event depends only on the section. The proofs `join_yes` and `join_no` check homomorphisms for the common clique joined to disjoint graphs, and `split_or` checks the promise version of one negation removal at the level of truth functions.
* [Twins.lean](Twins.lean) proves `clique`, `cover` by finite Hall, and `colour` for arbitrary edge slots with row, column and present bits. A clique is supplied by a map from a complete graph, injective because the target has no loops. The two palettes together have $`2h-1`$ elements for positive $h$. The theorem `capacity` proves the injection behind (7). Use maximal losers as labels on one block and use pairs of a coloring and an expansion cell as certificates. Soundness on the union of two covered words follows from literal cube closure.
* The probabilistic estimates, path fixes, identification of polynomial derivatives with actual pivotality, the degree computation on K3, vertex counts, external lower bounds, gate rewrites, accounting and asymptotics remain hand arguments or cited dependencies. Formalization is partial.

**Computation.** [sections.py](sections.py) checks all 32,768 labeled graphs on six vertices, counting 27,225 upward triangle crossings. It compares the exact pin arrays of triangle and an edge permutation that accepts a star, and verifies the graph derivative multiplied by the two-branch disagreement probability at four rational biases using all 64 tree assignments of two three-input majorities. It checks a clique or explicit coloring on all 530 settings of complete bipartite hosts of one, two and three rows in the two-vertex construction. There are 1, 4 and 15 maximal losing settings respectively. The tests compare their certificates pairwise. The five-cycle with its joined clique is checked for two through eight rows. These are finite verifications of the steps, with no sampling inference about large K3.

## Source checks

* K3 uses [Kardeş v1, equations (1) and (6)](https://arxiv.org/pdf/2612.00464v1#page=7). The local November 30 posting matches digest `eade554aa7c10ba926361097741c8b3b1fdf5ebd82dfa86b34ffc3be5bf6bf70`. Its lower bound is unnecessary. The prior [whole-profile control](https://github.com/amcnamara/research-complexity/blob/f392324934a6ce12e8f5139ae5482f4c1592a691/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-layers/result.md) uses ignored coordinates. That witness fails as soon as their named pins are imposed. The new question concerns other ways to realize the data.
* For the inverse, compare [forward modular composition](https://arxiv.org/pdf/1208.5658#page=6) and [diagonal partial derivatives in reliability theory](https://arxiv.org/pdf/1403.2247#page=3). Neither cited step uses the degree-drop inverse. I also checked [the Chow parameter comparison](https://www1.cs.columbia.edu/~rocco/Public/stoc08-full.pdf#page=1). The layer argument uses only its elementary sign test.
* For (5), I checked [Alon and Boppana, Theorem 3.11](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=13) and the precise formal parameters linked in [the reduction](packing.md#a-direct-separator-restriction). The source of the OR argument is [Cruz TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) as reproduced in [Thompson, Lemma 5](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3). I checked the latter PDF on pp. 3–4. The available local copy for Cruz contained HTML. The promise variant here is proved directly.
* For (6), [the earlier build receipt](https://github.com/amcnamara/research-complexity/blob/2251b98bb50a2eb70d262348349cac5e027b364d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) covers the separate matching dependency. I compared the local source bytes with public CSLib Frontier revision `377e003c2f0a2316cacab66131eab604dc40ad76` under `CslibFrontier/Computability/Circuit`. SHA-256 matched for `Clique.lean` (`4cf7587bf1507b1bd41afa4afe55d2a59b30fcde98b16d539fbdc2753545612b`), `Monotone/Clique/Closure/Asymptotic.lean` (`c31ed64b09c1df48817abe787556c816ae6e7c30a20425b4b3a8d60cec8c273d`) and `Boolean/HalfCliqueMatching.lean` (`fe8a523e1438f30558d1c5859d56ffd2df9d01dd93c3860c73caf1aa825e8e5c`). I did not rebuild the external library. The [selector projection](https://github.com/amcnamara/research-complexity/blob/2251b98bb50a2eb70d262348349cac5e027b364d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md) addressed exact HC. Its accepted-witness argument does not give a coloring of every losing graph.
* I searched the program and historical indices, local declarations and primary sources under pivotality, modular signatures, Chow parameters, clique versus coloring, matching and replication. The local index reported stale vectors. The academic graph uses S2AG CS of 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv of 2026-07 and arXiv metadata through 2026-12-25. Both preprint and journal queries for `1208.5658` and `1403.2247` resolved, with 7 and 1 S2AG citing items respectively, and empty reference lists. The Alon–Boppana DOI had 61 citing items and `1301.5149` had 10. The Kardeş preprint and Thompson DOI lacked S2AG coverage. No claim of priority, especially for forward reliability identities, replication, or the OR reduction.
