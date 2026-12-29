# Evidence for exterior support

Run at the repository root with Python 3 and Lean 4.19.0, using the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs
python3 -B "$d/supports.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Support.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Support.lean](Support.lean) checks monotonicity and minimality, exactness under inclusion at fixed rank, transport of a witness, deletion of all witnesses, combination of attainable ranks, the mask implication and the incidence sum. Axiom output for `lift` and `least` lists `propext`, for `hit` and `price` it lists `propext`, `Classical.choice` and `Quot.sound`. The other four lemmas print no axioms. The geometric and cost hypotheses are hand arguments.

[supports.py](supports.py) computes full reduced augmented equations on two exterior vertices of a triangle. It takes all 225 live pairs of exterior lists, then every live subword, 4,225 witness candidates altogether. Across the five rank indices it checks 1,125 tables and 18,000 coefficient comparisons after translations. Of 2,100 single-port deletions preserving liveness, 552 removed the last witness of a previously high first missing-pivot sign and 356 preserved that sign. The remainder started low.

The printed cases take the second exterior list full and give the first list as a bit mask with positions zero through three in binary tuple order. Delete permission one. At rank one, $`3\to1`$ changes support from high to low, $`15\to13`$ stays high, and $`10\to8`$ stays low. In the last case the off-index substitution of the raw bit would have read high initially. All three computations use exact subwords on the same physical permissions. The local control with ten assignments independently confirms affine rank nine, minimum tuple multiplicity two and maximum rank seven after a single effective deletion. The controls do not claim that either graph is the ordered host.

## Prior work and coverage

* The [earlier count](https://github.com/amcnamara/research-complexity/blob/85e695ffa6f0d166946bb62737eaeb487b90b001/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-coupled-windows/entries.md) and [attained indices](https://github.com/amcnamara/research-complexity/blob/5a49f6d49b7c0f5881a795c62f1bcb1cd51c67fb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-off-index/attained.md) distinguish semantic invariance and off-index signaling. The [alignment report](https://github.com/amcnamara/research-complexity/blob/06c488c6ee771f4449c308320dedc7a46db451ba/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-010129-alignment.md) asks for subword support. Its separate consistency-pruning conditions refer to other objects.
* Formula (1) of the [support argument](support.md) is the ordinary upwards closure of the Boolean predicate that requires both validity and the sign. See [Jukna v1, page 6 and Theorem 1](https://arxiv.org/pdf/2012.10976v1#page=6). That theorem studies circuits without zero hazards. [Ikenmeyer et al. v2, Theorem 1.3](https://arxiv.org/pdf/1711.01904v2#page=12) relate hazard-free and monotone complexity of monotone functions. Here each wire has a prescribed monotone truth table on raw words. No hazard-free implementation on a ternary input domain is assumed.
* Searched the shared semantic program and cumulative history indexes for signed projection support, minimal monotone extension, hazards and matched subwords. The local history and DOI vectors carried staleness warnings. Also searched the offline academic graph for partial Boolean extensions and hazard-free circuits, and checked references and citations for arXiv 2012.10976 and 1711.01904, journal DOIs [10.1137/20M1355240](https://doi.org/10.1137/20M1355240) and [10.1145/3320123](https://doi.org/10.1145/3320123), and [the STOC version](https://doi.org/10.1145/3188745.3188912). The snapshot is S2AG CS v2 dated 10 November 2026 with CS citing years from 2020 and abstracts from 2018, Crossref to arXiv July 2026 and arXiv changes through 25 December 2026 plus selected updates. Older references are incomplete. The preprint statements were consulted without a full edition comparison. Priority remains open.
