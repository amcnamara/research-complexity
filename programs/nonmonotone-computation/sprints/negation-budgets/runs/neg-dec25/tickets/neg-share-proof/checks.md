# SHARE decision on the tournament proof transfer

**Reject both general polynomial transfers.** On every orientation of a labeled tournament, a deterministic circuit can return a winner or a directed triangle in quadratic size in the vertex count $n$. Write $K$ for its number of distinct gates. Any static signed sum of literal refinements of those same witnesses which equals one pointwise costs a factor $`2^{\Theta((\log_2 n)^2)}`$ over this circuit, both for minimum support $T$ and for minimum absolute mass $M$. This is a worst-case obstruction to either $`T\le BK`$ or $`M\le BK`$ with polynomial $B$. The upper end permits replacing the choice of witness. No coefficients, auxiliary variables or input promises are supplied to the circuit. No additional variables or tolerance are allowed in the identity.

**A positive circuit consequence.** For an exact one-hot selector on $`n\ge4`$ vertices, the minimum of the number of binary ORs plus the number of NOTs other than direct input complements is **exactly** $`n-4`$. The proof handles all rewrites and unrestricted reuse. The lower bound from signed expansion alone would give order $`\log^2 n`$ for this gate measure. A direct restriction gives the sharp linear bound. All gates including input complements are charged in total size. The ordinary NOT budget counts every NOT, and can be logarithmic with ORs available.

These are candidate receiving results for [reuse](../../../../../../OBLIGATIONS.md). This ticket concerns a total search relation with multiple answer labels. It leaves the register's one-output decision question open. No lower bound on unrestricted Boolean circuit size for a hard language follows from this obstruction.

## Evidence and scope

| What is being charged | Finding | Pin |
|---|---|---|
| [Selector gates and unfolding](selector.md) | Binary $`\Theta(n^2)`$, one-hot $`\Theta(n^3)`$, explicit unfolded one-hot forest $`\Theta(n^5)`$. The first selector's one-hot output has the full chain inversion cost. | `efbd00bbcf3cc963d3e4cef994fed565e2feb46a` |
| [Unrestricted identity (2)–(5)](transfer.md) | Even paying for the unfolding leaves superpolynomial loss. Coverage alone costs exactly $`n+2\binom n3`$. | `c6293d23c3588c10b6b495983f92ca9b4f6e848a` |
| [DAG conversion (6) and exact gate minimum](gates.md) | One product expansion per output costs at most $`2^u3^o`$ for $u$ internal NOTs and $o$ ORs in its cone. A $b$-bit answer with a fixed decoder forces $`u+o+b\ge n-1`$ using whole-circuit counts. | `653f65cca3f4a8d376e01aa70f9dfea1cbababa2` |
| [Shared restriction in Lean](Restriction.lean) | Simultaneous reduction of all earlier wires to conjunctions, then freezing a binary answer. | `d1ca897d7eacea74a326a12bd1f0064a5b443f15` |
| [Retaining choices (8)–(10)](choices.md) and [gate replay](replay.py) | For the first selector, optimal signed cost $`2^{n+1}-n^2-2`$ for both measures when each answer must be reproduced separately. Nonnegative cost is factorial. | `43d336757055c7b1b705923735faf2d61f464eb5` |
| [Real support and mass in Lean](Tensor.lean) | The disjointness matrix inverse certifies both lower bounds for the restricted indicators. | `e37e47b1ae5987745a06a2876cdfffe3218eeeed` |
| [Compatibility (11)–(14)](priority.md) and [priority replay](priority.py) | Bounded degeneracy gives a linear conversion for test lists. Every polynomial cover allows $`\Omega(\log n)`$ independent flips. Polynomial priority lists implementing the first selector allow $`\Omega(n/\log n)`$. | `f548db3bec5df6ad527a32386c202ab9cebcb112` |

Width and repetition are separate controls. Each first-selector flag has a formula using each comparison at most once and a width-three ordered branching program. Another selector uses CNF clauses of width at most three for every flag. For one hard flag even clause width two and a single read suffice on the two-literals-per-block restriction. The arguments about full identity cost use **all** tournaments. The restriction to two literals is only for the extra price of preserving answers.

A read bound across an entire forest is different. Each comparison belongs to two stars and $`2(n-2)`$ directed triangle labels. Each of those outputs must depend on this bit in every exact one-hot selector. Start from the private input realizing only that label and flip the comparison. The label becomes invalid. Thus a forest with distinct output trees must contain at least $`2n-2`$ occurrences of each comparison across those trees. Requiring one global occurrence with no fan-out would remove the circuits under test.

## Prediction, sources and comparison

I recorded the receiving prediction at the starting checkout `4301fd1d2b86ed06cce6a3808f6f9dbb85089598` before inspecting the proof. My exposure was the assigned test, the program map, elementary tournament facts and prior circuit work. I predicted an efficient selection circuit and no constant-factor transfer for either measure, with a possible superpolynomial loss if the terms were restricted to literal cubes. A short disjoint partition or the cost of unfolding the circuit were competing explanations. The [cross-program brief](https://github.com/amcnamara/research-complexity/blob/0e2df15306039ccddae10ce904bdbea0bc5721cf/programs/README.md#cross-program-challenge) and the [supervisor's prediction](https://github.com/amcnamara/research-complexity/blob/4301fd1d2b86ed06cce6a3808f6f9dbb85089598/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-070558-linear-tape.md) specify this direction. The explicit circuit uses a maximum prefix index instead of the elimination bracket I first contemplated.

* The [assigned review](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md) at `499b4c7c01a23efe920cc08283def77f3d4a9c78`, SHA-256 `8bdbea4ea78e6497e75c46be892395d5faaa29e6b892c2d3312c424a4a9fc149`, confirms the first mass bound at `7dc259d7786f0365906407946d239a1175225214`. I used its exact statement for $M$ and its fixed-block vanishing before averaging for $T$. The restriction argument for support already appears in the [hour-one report](https://github.com/amcnamara/research-complexity/blob/2f928da38e59c1289fb452411836b2be567077dc/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/reports/2026-12-26-052058-hour-one.md#a-large-term-in-each-restriction). The [checked balanced upper bound](https://github.com/amcnamara/research-complexity/blob/56464b631f16faf61c752bee85b0ce4d15356ea7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) gives one list controlling both costs. These are inputs to this comparison. I did not replicate the signed rank construction or certify its external priority.
* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), [Definitions 5–9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=5), Definition 30 and Theorem 32 give the twins, multiplier costs and the nonnegative $`2^n-n`$ construction. I checked the [ledger](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv) PDF with SHA-256 `a401a225e14eb2fbb7440508c5cb6f8ed44e1d1273927220ee16d5a0522e3bc1`. Match a directed edge to its win literal, swapping twins as needed. The bit convention in the selector fixes which way the chain is traversed. On Boolean evaluation the side equations vanish. Expand the paid multipliers into cubes, discard contradictions and merge. This cannot increase either list length or absolute sum. The comparison here is on the resulting functions. Neither an efficient symbolic proof using extension variables nor a lower bound on arbitrary dynamic proofs is implied. The [preprint's six-vertex value](https://arxiv.org/pdf/2205.03577v1#page=15) of 52 is for the unrestricted real mass. It is consistent with all our larger prices for preserving particular outputs.
* [Markov](https://doi.org/10.1145/320941.320945) and [Fischer](https://doi.org/10.1007/3-540-07407-4_9) give the system and simultaneous inversion background. The selector proof uses the chain test on a particular complete map. The optimum $`n-4`$ concerns a different gate measure and uses the four-vertex Potechin–Zhang partition at its base. [PRIMAL's degree comparison](https://github.com/amcnamara/research-complexity/blob/b032da4373ebd584d814385bc14b73558dd6b86c/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal/limits.md) supplies the related star counting idea.
* For individual indicators compare [Chattopadhyay, Dahiya and Lovett, generalized monomials and Theorem 1.8](https://arxiv.org/pdf/2507.13963#page=4), [Restriction Trees for Sparsity and Applications](https://doi.org/10.1145/3798129.3800895) and [Liu on symmetric functions](https://arxiv.org/abs/2608.06256). Exact and approximate sparsity in the basis of all subcubes are related questions. Here each label's cubes must force that answer, and intersecting with its validity cube enforces this at no extra cost for exact representations. The exponential calculation is an exact product argument. It needs no approximate-degree premise.

I searched the shared and historical indexes by text and meaning, the local libraries including rank declarations, the academic graph, and web sources on ordering, signed subcubes, separation by restrictions, comparison circuits and disjointness. The S2AG CS snapshot is dated November 10, 2026 with citing years from 2020 and abstracts from 2018. Crossref to arXiv coverage runs through July 2026 and arXiv metadata through December 25. Some semantic vectors were stale. The preprint citation entry for `2205.03577` had one citing item while the conference DOI did not resolve to a corpus ID in the local graph. I also checked the [citation ledger](../../../../../../../../metrics/2026-12-25-circuits/citations.tsv) and the later sparsity record. The ECCC copy of TR25-101 was unavailable when opened directly. These are incomplete searches. Priority and independent review of this return remain open.

## Reproduction and proof boundaries

Run from the repository root with Python assertions enabled. The second Lean file uses the sibling mathlib checkout. The first imports only Std.

```sh
set -e
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof
export PATH="$HOME/.elan/bin:$PATH"
lean +leanprover/lean4:v4.19.0 -t0 -DwarningAsError=true "$d/Restriction.lean"
(
  td="$PWD/$d"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  lean -t0 -DwarningAsError=true -j 3 --root="$td" "$td/Tensor.lean"
)
python3 -B "$d/replay.py"
python3 -B "$d/priority.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

`Restriction.lean` works with an explicit topological list of semantic wires over tournaments. The two polarities are available as directed comparisons. The theorem `restrict` makes **all** wires cubes on one block using at most one deletion per OR or internal NOT. The implications `price` and `binary` take the terminal obstruction as a hypothesis. The facts that the live block remains unrestricted, that valid answers lie within it and that five-vertex cubes give the bounds on stars and triangles in (7) are hand arguments. The theorem `noFive` checks the last integer contradiction given those counts.

`Tensor.lean` proves the inverse identity and the signed support and real mass lower bounds on two variables per block after restriction. The passage to this restriction, nonnegative case, selector correctness, counts of gates and combinatorial upper bounds are hand arguments. Lean 4.19.0 reported only `propext` and `Quot.sound` for `noFive`. All eight other printed declarations additionally use `Classical.choice`.

`replay.py` represents each gate by its full truth table, counts distinct gates in the reachable cones and computes the exact unfolded count. It checks both encodings of the first selector, the chain, every output flag, the signed expansion after merging by a zero sum of squared residuals, and the positive partition by disjoint unions. The implementation minimizing $r$ also checks every wire after moving vertices $`5,6,\ldots`$ below the live block. `priority.py` checks (14) and the signed sums for the first selector separately. Counts below are for the printed gate implementations, without minimizing gate size.

| Vertices | Inputs tested | Binary gates | One-hot gates | Unfolded one-hot | Priority terms | Signed (8) | Nonnegative (8) | Signed (8) at minimum $r$ |
|---|---|---|---|---|---|---|---|---|
| 3 | 8 | 20 | 15 | 22 | 5 | 5 | 5 | — |
| 4 | 64 | 45 | 39 | 114 | 14 | 14 | 16 | 12 |
| 5 | 1,024 | 81 | 75 | 381 | 41 | 37 | 65 | 33 |
| 6 | 32,768 | 128 | 125 | 995 | 128 | 90 | 326 | 82 |

**Next decision.** Independently check the support implication at the pinned vanishing step and the simultaneous deletion argument with arbitrary reconvergence. The sharp gate test uses one output bit per witness. A separate unresolved comparison is the best number of ORs plus internal NOTs for a binary selector with only logarithmically many output bits. The lower bound here is linear up to the cost of the output bits. The quadratic construction leaves a gap. No work on that extension is required for the negative verdict on (2).
