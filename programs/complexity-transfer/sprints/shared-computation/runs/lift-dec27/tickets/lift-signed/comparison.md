# What transfers, and how to replay the comparison

The [cost ledger](result.md) uses exact pointwise sums on the same inputs as the covering graph. The [additional examples](groups.md) change the formula explicitly. All new statements are candidates. The earlier checks support the cited premises alone.

## Field choice and the output convention

[Göös, Kamath, Robere and Sokolov, ITCS 2019](https://doi.org/10.4230/LIPIcs.ITCS.2019.38), section 3, Theorem 6, third line, take constant arity, $N$ variables and $`m=N^C`$ for a sufficiently large constant $C$. In their stated fields, prime fields and the reals, the conclusion is

```math
\log\chi_K(S(F)\circ\mathrm{Ind}_m)=\mathrm{NS}_K(F)\cdot\Theta(\log N).
```

The theorem uses Nullstellensatz degree over the chosen field and counts labelled rank-one terms. The PLS line uses a different proof quantity, resolution width. The exact identities here are in the Boolean quotient. For comparison a formal proof restricts pointwise to an identity. Expand its multipliers into monomials and use the terms surviving multiplication by their clause violations. This preserves the degree bound. Conversely a refining cube uses the clause's literals and the remaining literals as a multiplier. After summation, degree-preserving multilinear reduction charges Boolean equations for repeated powers and yields the same identity by uniqueness on the cube. Over the two-element field this comparison uses the Boolean equations explicitly if needed. None of the fixed-alphabet lower bounds here depends on transferring a convention for those equations.

Thus a low-degree integer identity that survives reduction in every field, as on the full $`F_n`$, is compatible with small field partitions at large polynomial $m$ and enormous real mass. The pyramid block permits high field degree and small resolution width simultaneously. The contrasts already visible at large $m$ should not be credited to the constant-alphabet arguments.

[Pitassi and Robere, STOC 2018](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf), Theorems 1.1 and 3.5, give the all-field span program and degree comparisons. Their Appendix treats GEN on pyramids. Their canonical search output in Definition 2.11 includes Alice's addresses on the certificate. For a clause of width $w$ one can forget the addresses for free or supply them by splitting the Alice side of a term into at most $`m^w`$ pieces. Each piece stays rank one. For a covering DAG one can add a binary address tree to each terminal, at most $`2m^w-2`$ extra nodes per terminal. These operations concern that particular change of label.

[de Rezende, Meir, Nordström, Pitassi, Robere and Vinyals, v1](https://arxiv.org/pdf/2001.02144v1), Theorems 3.4 and A.7–A.8, give a rank method for much more general gadgets. For gadget rank $`r\ge4`$, arity $k$ and degree $d$ the displayed lower estimate in A.8 is

```math
\frac1k\left(\frac{dr}{eN}\right)^d\exp(-6N/r).
```

This numerical estimate becomes vacuous at fixed $r$ on the raw pyramid with $`d=\Theta(n)`$ and $`N=\Theta(n^2)`$. The [previous in-repository lift](https://github.com/amcnamara/research-complexity/blob/8e2513b64b65d22aed04953c89eda27f1da1fde1/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift/transfer.md) uses field-uniform bounds from degrees and dimensions. [Here](paths.md) the full column space is computed from precisely which monomials occur, and the site crossing controls the entire downward closure. The OR substitution in [the supervisor's comparison](groups.md) uses a hit probability, with no assumption that a product gadget realizes every possible larger table.

## A cost that does survive a different change of model

For fixed labels the distinction also appears in Definitions 14 and 15 and Remark 9 of [the ITCS paper](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=19). Here are the precise conventions.

For the PLS protocol use the covering DAG vertices. Each reports its successor and a level. On a pair outside its own rectangle give the vertex a level above all ordinary levels and send it to the root. The root contains every input. Inside a rectangle use a fixed level strictly decreasing down the DAG, send an internal vertex to a containing child, and let a sink point to itself. Only strictly decreasing edges count. Thus every sink in the resulting graph bears a valid answer even at vertices unreachable from the root. Checking membership in the current rectangle and its first child needs at most four public bits. Levels and pointer names follow from the fixed vertex and transcript. This costs $`\log_2(\text{node count})+O(1)`$.

For a PPAD protocol use $W$ vertices, a distinguished $`v_*`$, a fixed output per vertex and public deterministic successor and predecessor reports of at most $q$ bits per vertex. Keep precisely the mutual edges. The older [directed endpoint argument](https://github.com/amcnamara/research-complexity/blob/c0e9c9d5fc81e023b2050c8f7887349749ee466e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-allfields/rectangles.md#every-directed-endpoint-protocol) supplies a unit bound. For each $v$ run its report and those of the two proposed neighbors, partitioning into at most $`2^{3q}`$ rectangles. Use the constant weight

```math
1[v=v_*]+\deg^-(v)-\deg^+(v).
```

It is zero at a proper distinguished source with an outgoing edge. A nonzero weight requires a valid label by the specified source and sink conditions, including a possible weight two at a distinguished sink with an incoming edge. All edge contributions cancel in the sum. Splitting weights into signed units gives

```math
R_m\le U_m\le 2W\,2^{3q}.
```

Consequently $`\log_2 W+q=\Omega(n+\log m)`$ on $`F_n`$ and $`\Omega(n\log m)`$ on $`P_n^*`$ for $`m\ge2`$. At fixed $`m\ge2`$ these are tight up to constants. The representative tree costs $`O(n)`$ public bits then. Use one triangle per label in a disjoint directed cycle cover. Open just the chosen triangle to a path entered from $`v_*`$, with its last vertex reporting the chosen label. All three vertices bear that label. Choose the root's predecessor and the endpoint's successor so neither introduces an extra mutual edge, for example self pointers at these two missing ports. All reports can first run the tree. This comparison retains the public reports and labels. It gives no converse that converts an arbitrary signed partition into such a protocol.

## Reuse and relabelling

The simulation in [the opening bound](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/complexity-transfer/BASELINE.md) specializes the resolution simulation in [Garg, Göös, Kamath and Sokolov](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=6), sections 2–3. The [fixed proof](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/resolution.py) and [count file](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/inventory.py) are inherited. The new comparison uses shared premise entries on that trace and counts all sinks. This work has no independent review status for the opening bound.

[Song, 9 October 2026 deposit](https://zenodo.org/records/23256112), Definition 5.1, fixes one image for **every** ordinary KW rectangle, preserves the full root, empty rectangle and **every binary cover**, and assigns one fixed source answer to each maximal signed literal rectangle. Lemma 5.2 gives monotonicity and the singleton union representation. Thus an entire target DAG can use the same image of a shared node on each arrival. A terminal contained in a signed literal rectangle inherits that literal's answer by monotonicity. On a nonempty rectangle always differing at a fixed binary coordinate the orientation is fixed by the product property. Empty images may be discarded. The definition has no license for input-dependent relabelling.

Proposition 5.3 extracts a necessary cover by at most $`2N'`$ labelled rectangles for target input length $`N'`$. A short cover by itself specifies neither a global image map nor a graph routing every pair. There is also no signed coefficient rule in the union identity. On our regular inputs the clause-address cover already has polynomial size for polynomial $m$ even where unit partitions are exponential.

[Sheshadri's preprint](https://arxiv.org/abs/2607.23471) and [December deposit](https://zenodo.org/records/25225536) concern DAG-like Lovász–Schrijver proofs with squares. These are one line of evidence. Neither the use of a DAG in that proof system nor the word “cover” supplies a simulation into the present partition model.

## Attribution and priority

The [weighted mass argument](descent.md) uses the orthogonality method of [Lee and Zhang](https://arxiv.org/pdf/1003.1443v1) following Sherstov. [Potechin and Zhang](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) study coefficient size. The [previous local all-field example](https://github.com/amcnamara/research-complexity/blob/2aa4f071a95e742e8a90e30a2b561fbb9d88e469/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-allfields/handoff.md) already separates term counts from real mass using grouped inputs and different test labels. The present binary comparison uses all literal clause labels and every individual helper table of the direct four-occurrence example, with no extra inner parity grouping for the Index alphabet. [The path note](paths.md) gives the specific site percolation premises and the separate contour proof. Credit the OR-group corollary to the sprint supervisor. The additional encoding in [the comparison](groups.md) places address bits in a new formula.

Search covered both project collections under signed rectangle, real mass, pebbling rank and oriented percolation, scholar searches on lifting Nullstellensatz and citation checks around the papers above, including arXiv:1003.1443, 2205.03577, 2001.02144 and 2607.23471. I checked the cited paper statements and the two deposits directly. [Index coverage](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/2026-12-27-search.md) is partial, and the local citation search also has date and subject filters. Semantic coverage is incomplete. This is a scope comparison. Priority remains unresolved.

## Replay from the repository root

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed"
for source in fibres binary paths regular groups
do
    python3 -B "$work/$source.py"
done
python3 -B programs/complexity-transfer/control.py
node graph/github_math.cjs "$work"/*.md
node --test graph/test_markdown_math.cjs
```

[The trace check](regular.py) verifies SHA-256 digests of the two pinned dependencies before import. It checks 32,768 local word, pin and input cases and the two evaluations of the top coefficient on 54,434 refining cubes through side four. It records the prescribed proof on sides two, three, four and eight and counts every address entry of its used clauses arithmetically for $`m=2,4,6,256`$. At $`m=4`$ those allocations are 635,119, 1,767,591, 3,454,047 and 15,739,711 nodes respectively, before further pruning. These are feasible sizes from the trace. No optimality claim is involved.

[The fibre test](fibres.py) covers 4,070 projection cases and 74,425 input pairs. [The binary test](binary.py) covers 5,200 restrictions, 39 nonempty switch masks and 7,776 row and label combinations. [The path test](paths.py) checks full columns on selected small instances and all supports through side five. [The grouped test](groups.py) checks the hit probabilities, local split, table maps and address elimination. The opening control separately tests the simulation on a small example.

Use the sibling Lean checkout with Lean 4.19.0 and the pinned mathlib dependency. From the same root run

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Contraction Crossing Rows Hits
do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$file.lean"
done
```

Each printed theorem uses only `propext`, `Classical.choice` and `Quot.sound`. [Contraction](Contraction.lean) verifies the orthonormal family and weighted slice estimates. [Crossing](Crossing.lean) verifies the deterministic path comparison. [Rows](Rows.lean) verifies the grouped inequality and shifted sums. [Hits](Hits.lean) verifies the exact grouped weights. These lemmas leave the model translations, constructions, analytic estimates, imported mathematical results and asymptotics to the written proofs. No independent review of these new steps is claimed.
