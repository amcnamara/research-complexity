# How many ordered guesses can cover a weight transcript?

**ESCAPE · circuit · candidate obstruction.** For the canonical separator the answer is linear if each rule reads a bounded number of intervals of length $`O(\sqrt P)`$ in one common ordering. This holds even for signed tests with different intervals in every rule, arbitrary overlap, arbitrary order and unlimited description. For arbitrary locations I obtain the correct order $`P/\log_2 P`$ under a constant-success randomized relaxation. A deterministic pointwise $`o(P)`$ menu with unrestricted priorities remains open.

## Comparison at the assigned cap

Use the exact graph and charge from [the assigned revision](https://github.com/amcnamara/research-complexity/blob/4284347349e6bb7496761d6eadb19c0845ddc7ec/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-spread/spread.md#exact-scope), fixed before budgets. The [implementation](bundles.md#physical-separator-and-actual-not-count) accepts above every coherent row and rejects below every common two-address table word with zero error, with arbitrary other answers. All physical binary ANDs and ORs and unary NOTs cost one each including input complements, producers and shared gates. Wires, constants, inputs, depth and fan-out are free. At $`P=16v`$ this uses $`O(P^4)`$ gates, within $`P^8`$ for all sufficiently large orders. There are exactly
```math
 k=\lceil\log_2(P+1)\rceil
```
NOTs, whose actual input bits code the total port weight. The construction works at every order in the stated range. No change of graph, degree or subsequence is used. Fixing a coherent row high leaves $`n=15v`$ independent bits on the positive closure.

Each menu entry has a fixed order of signed conjunctions of original port literals, each with a fixed output word, the last unconditional. Only the first satisfied test in each entry counts. There is free choice among the $B$ answers for each positive, and no correct-entry selector in the circuit. Let $S$ count all rules, with $S$ polynomial in $P$. The following restrictions give stronger obstructions than the unrestricted floor for this transcript.

| Setting | Bound on $B$ | Decisive step |
| --- | --- | --- |
| [Rules local in a common ordering](bundles.md#two-consecutive-block-sizes) | $`\Theta(P)`$ | Two consecutive block sizes keep order $P$ distinct weights while any one priority search needs only bounded second moment of the number of block reads. |
| [A shared set of priority searches](priority.md#when-many-entries-reuse-one-priority-order) | $`15v-o(v)`$ or more when $`J\log_2(2S)=o(v)`$ | Fix the $J$ search results on a cube of almost full dimension. Even arbitrary postprocessing to $B$ candidates cannot beat the count there. |
| [Few terms true together](priority.md#a-penalty-for-little-overlap) | $`\Omega(P/\sqrt{\log_2 P})`$ | Bound the probability at a target layer by the term's mean mass under uniform layers. Require bounded average overlap per list after removing rules that never win. This includes polynomial-size decision trees. |
| [Arbitrary signed rules](priority.md#a-cost-for-changing-the-first-satisfied-rule) | $`\Omega(P/\log_2 P)`$ even at constant success on the central layer law | Count first-index changes along a chain and charge their expected number to winning-index entropy. |

[Geometric sampling](priority.md#matching-the-randomized-scale) gives a distribution on polynomial descriptions with $`B=O(P/\log_2 P)`$ and success above $`7/10`$ for **each word separately**. Hence any one law has a deterministic menu of this size covering a constant fraction. The construction uses just two shared priority orders per draw and by the second row cannot give an everywhere correct deterministic menu at that price. The pointwise quantifier is essential. In particular a single hard input distribution with vanishing success for every menu of this size cannot be the requisite obstruction.

## Relation to the main question

The [supervisor's priority bound](https://github.com/amcnamara/research-complexity/blob/ee3b871996dbb70361d89162d8d042de1658ac5b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-010342-priority.md#what-a-menu-can-predict) at `ee3b871996dbb70361d89162d8d042de1658ac5b` gives the $`P/\log_2 P`$ floor more generally for arbitrary separators by a compatible sparse restriction. It uses the [sparse restriction lemma](https://github.com/amcnamara/research-complexity/blob/53e7db1fea5edd5fec5b746cde5c08e577ae34df/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-193342-restrictions.md#an-arbitrary-choice-of-nots) and [the three lower premises](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication) of simultaneous induced packing, rational fixed-alphabet Index lifting and connected rational Tseitin degree. The sparse lemma and general menu argument have their own review status. I use the supervisor's technique for shared searches on the full residual cube. The new canonical bounds and geometric estimator require none of those lower inputs. The independent chain proof also measures error on a specified law. No argument uses a pooled span experiment.

A growing saving for arbitrary separators at this same cap would give $`2^k=o(P)`$, hence a deterministic $`o(P)`$ menu of **constants** just by listing all transcripts. A positive menu result by itself need not give such an implementation. The correct entry may depend on the whole input, and the diagnostic gives no circuit for choosing it or replacing any NOT. Conversely the lower bounds here restrict the supplied total-count implementation. They do not rule out another separator with a growing saving or another transcript admitting a small menu.

## Attribution and remaining test

* [Rivest, 1987](https://people.csail.mit.edu/rivest/pubs/Riv87b.pdf) gives the decision list model. [Lovett, Wu and Zhang, v2, Theorem 1.1](https://arxiv.org/pdf/1909.10658v2#page=2) approximate bounded-width lists by sublists under the uniform distribution. [Rossman, ITCS 2021, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol185-itcs2021/LIPIcs.ITCS.2021.70/LIPIcs.ITCS.2021.70.pdf#page=3) bounds expected decision list size after random restriction. These are distinct from covering an exact count by the outputs of several lists. Our proof of (2) in [the dispersed comparison](priority.md) needs only the elementary survival probability of one term.
* Randomly substituting original coordinates to sample a bias is classical in the coin problem and approximate majority literature. See [Limaye et al., pp. 5–6](https://arxiv.org/pdf/1809.04092#page=6). Here the first success of a run of equal signs gives an interval, and the diagnostic must output individual integer weights via different fixed lists.
* I checked the program index, semantic and historical matches for decision lists and Hamming weight, and public primary statements. The historical index reported stale vectors. The paper index reported S2AG CS of 10 November 2026, citations from 2020, Crossref links to arXiv of July 2026, and arXiv metadata through 25 December 2026. I checked both citation directions for the [Rivest DOI](https://doi.org/10.1023/A:1022607331053), the two decision-list arXiv identifiers, the [STOC version](https://doi.org/10.1145/3357713.3384241) and [ITCS DOI](https://doi.org/10.4230/LIPIcs.ITCS.2021.70). The ITCS identifier did not resolve locally. The local entries for the compression paper had five citing records and no references, and for the shrinkage preprint twenty-one references and no citing records. This is partial coverage. Priority remains open.

The decisive remaining case has dispersed literals, substantial overlap and many genuinely different priority orders. A useful attempted construction should be tested on the common restriction in (2) before estimating its average hit rate. For independent review, check the conditional law at a reached leaf in [the block proof](bundles.md#why-two-sizes-matter), including the random stopping time, and both directions of the first-index change in [the chain count](priority.md#a-cost-for-changing-the-first-satisfied-rule).

## Replays

Run from the root in Bash, with the external mathlib checkout as indicated.

```bash
set -euo pipefail
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-priority-upper
for name in bundles priority; do python3 -Bu "$d/$name.py"; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean; "$HOME/.elan/bin/lean" --version; for name in Bundles Priority; do "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$name.lean"; done)
git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs | tail -9
```

[Bundles.lean](Bundles.lean) and [Priority.lean](Priority.lean) check five finite steps at trust zero with warnings fatal using Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All `#print axioms` results involve only subsets of `propext`, `Classical.choice` and `Quot.sound`. [Block replay](bundles.py) and [priority replay](priority.py) are finite checks with counts in the respective notes. The probability bounds, full circuit realization, and passage to asymptotic families are hand deductions. No independent verdict is claimed.
