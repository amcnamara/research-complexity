# Decision on additive relations among simultaneous queries

**TENSOR · author result, 31 December 2026.** In the [exact real model](../../../../SPRINT.md), neither $`\Omega(u^2/\log u)`$ nor $`\Omega(u^{3/2})`$ follows here. A proof from the rank of the raw defects alone fails. The main positive result is [the distinct-reading bound (10)](overlap.md). It matches the credited rate for a class of decoders, including arbitrary overlap and cancellation within the class.

Let $D$ take each label axis to the corresponding stored matrix, $`D B_a z=az^\top`$ for all $z$ and let $s$ bound the **union** of all indices read for a query. There are at most $`u^3`$ arbitrary real measurements. Neither the list nor the coefficients can depend on the data or readings. Recovery is exact. There is no bound on precision, conditioning or decoding time. For any exact scheme the full additive quotient of the used label span has dimension $`u^2`$. If the decoder splits into any finite number of pieces, each using at most $p$ of the same $s$ labels, and each projected piece respects addition of inputs with disjoint binary digits, the dimension $`d_*`$ left in any such common projection killing the total defects satisfies

```math
                      d_* = O\left(sp\,\frac{\log u}{\log\log u}\right).
```

Thus constant $p$ and $`d_*=\Omega(u^2)`$ force $`s=\Omega(u^2\log\log u/\log u)`$. [CONSTRUCT at the credited revision](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md) attains the matching upper rate with $p=1$ and $`d_*=u^2`$. The slot responses are linear in all binary digits. Some ordinary carries must cancel across slots. See [the exact distinction and credit](splitting.md). The earlier radix and Strassen observation is shared between [CONSTRUCT's original publication](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md) and the [parallel TENSOR derivation](https://github.com/amcnamara/research-complexity/blob/556aa5abebecf05826f7e18f05a3813e5a9a3ab1/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md). Count that once. The stronger estimate uses the supervisor's fixed counts and [Keewoo Lee's extraction and pruning](https://arxiv.org/pdf/2612.07975v2#page=7). It is a hand proof with the [formal coverage given by CONSTRUCT](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/evidence.md).

## What failed and what could replace it

| Proposed inference | Test and outcome |
|---|---|
| Large rank of one kernel of additive defects forces a long common list | [The used quotient](amplification.md) is always full for exact recovery. [The mask example](colors.md) attains defect dimension $`L-u^2`$ with the credited short lists. |
| Choose the best representatives on a fixed list, or optimize every query separately | [The color test](colors.md) survives deletion of one eighth of the queries from the local tests. [Shortest lists](splitting.md) can leave only $`O(up)`$ dimensions for every split. |
| Reselect anywhere and project the physical measurements | [Equation (13)](overlap.md) obstructs all such splits for every fixed $p$ and $`s=o(u^2)`$ on one full dictionary. It requires killing the entire kernel. Changing the decoder on exceptional axes can make some kernel directions invisible and restore $`d_*=u^2`$. |
| All of this is just a choice of output basis | Invertible changes transport the tests in both directions, even with bad conditioning. The [earlier rank and reuse result](https://github.com/amcnamara/research-complexity/blob/556aa5abebecf05826f7e18f05a3813e5a9a3ab1/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/reuse.md) concerns individual output costs. Here the tests concern additive functions across queries. |
| Control the pieces after redesign | [Equation (14)](directions.md) permits arbitrary enlarged subspaces of mean dimension $`O(s)`$ and unrestricted supports within each. One still has to obtain many digit-linear functions of small mean layer rank from the cubic dictionary. |

Two equivalent unrestricted formulations are [the amplification of a partial additive quotient](amplification.md) and [the enlargement criterion](directions.md). For example, proving $`d=O(u s^{2/3})`$ uniformly over arbitrary decoder arrays, or achieving the enlargement criterion at $`R=\lceil\sqrt u\rceil`$, would give the minimum target. The latter would suffice even with no additional physical representation of the enlargements. A concrete test for a new argument is to take the span of all functions of mean layer rank at most $R$ valued in the selected spans and exhibit enough output directions **after** an enlargement of mean dimension $`O(s)`$. Exact optimal lists without enlargement can have zero such directions. Both adverse dictionaries admit repairs at the original table budget. There is no uniform repair estimate relative to an arbitrary scheme's cost.

The [signed reuse obligation](../../../../../../OBLIGATIONS.md) concerns actual physical maxima. There is no new unconditional lower bound meeting a sprint threshold, no converse to either transfer, and no geometric or complexity-class conclusion. The settled quadratic refutation is input to the tests.

## Sprint controls

* One coordinate output costs at most $u$ raw entries. Up to $`u^2`$ preselected queries can each have all $u$ answers stored. The planted examples exploit this deliberately. The bound (10) uses the entire cube of low digits within the grid.
* Counting each list independently stops by $`s=3u`$. With $`L=u^3`$ the single binomial term is at least $`(u^2/3)^{3u}\gt u^{4u}`$ for large $u$. In contrast, (10) uses the repeated ranks across all layers, and (7) uses a single projection and shared mask coefficients across many lists.
* Let $`h=\lfloor u/2\rfloor`$. For any one output, lists of $h$ dictionary columns span at most $`K^h`$ grid points per list by pivot coordinates. The fraction covered for at least one of the $u$ outputs is at most $`uL^hK^{h-u}\lt1`$ eventually after padding to the full cap. Some query forces more than $h$ contributing labels per output simultaneously. With at most $q$ nonzero columns per matrix this gives $`\Omega(u^2/q)`$. Dense matrices allow $q=u$. The overlap proof instead charges the incremental image rank on the **same** query, even when the same reading occurs repeatedly with opposite signs.

## Exact controls and verification

[check.py](check.py) exhausts the $u=2$ grid with $K=16$ and $L=8$, computing spans over the rationals. It tests both outputs, all 18,496 legal triples and all 6,561 disjoint-bit triples. A determinant-one output transformation with entries of size $`10^{40}`$ checks the transported equation exactly. The enlarged defect rank below is in the full label space. The surviving dimension is computed as $`\dim(V+H_*)-\dim H_*`$.

| Test | Maximum common cost | Used dimension | Full defect rank | Enlarged rank | Surviving |
|---|---:|---:|---:|---:|---:|
| Two color copies, pieces indexed by copy and coordinate | 4 | 8 | 4 | 8 | 0 |
| Same decoder, pieces aligned across copies | 4 | 8 | 4 | 4 | 4 |
| Paired masked coordinates, split the masks by parity | 8 | 4 | 0 | 4 | 4 |
| Same masked dictionary, change only the two axis decoders | 8 | 8 | 4 | 8 | 0 |

In the last two tests, writing $`E_j`$ here for the four individual coordinate matrices, the readings are $`E_j+N_j`$ and $`N_j`$ with $`N_j=E_j+\mathbf1`$ and $`\mathbf1`$ the all-ones matrix. The first decoder subtracts masks. The second uses the mask basis alone at the coordinate queries. The script scales coefficients by five to clear denominators. Separate tests cover unequal and zero layer ranks, equality in the repeated-basis concentration bound, 32 signed uses of only four readings, the singleton and pair equations of (14), the profile arithmetic and the sprint counting estimates. These are controls on the formulas. They do not instantiate the asymptotically large generic masks or prove the rate.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive
python3 -B "$d/check.py"
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in Amplify Local Layers Overlap; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
 done)
node graph/github_math.cjs "$d"/*.md
```

Lean 4.19.0 verified [the profile exponent and digit size](Amplify.lean), [the maximal contraction](Local.lean), [dyadic collision inequality](Layers.lean) and [one joint growth step with the same label budget](Overlap.lean). All five axiom reports together use only `propext`, `Classical.choice` and `Quot.sound`. Remaining inputs, dimension reductions, probability estimates, generic counts and assembly of the full statements are hand proofs. This is author evidence.

## Comparisons and coverage

The direct concentration input is [Ferber, Jain and Zhao, published Theorem 1.10](https://doi.org/10.1017/S0963548321000377), [preprint Theorem 1.11](https://arxiv.org/pdf/1808.07222#page=5). It bounds a point probability by the average rank of an even number of blocks in the exponent. [The digit proof](digits.md) applies this after quotienting by one list and uses the full additions to force ranks in every block. It records earlier [MIX's use with independent sources](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/metrics/information-dec20b/j20-mix-minor.md). The [contraction comparison](splitting.md) uses [Briët et al., Lemma 2.4](https://arxiv.org/pdf/2306.01718#page=17). [Vrana and Zuiddam, Lemma 3.7](https://arxiv.org/pdf/2611.34664#page=24) allow an additional logarithm in the finite-group spanning comparison in [the amplification proof](amplification.md). [RECURSE's binary sign table after (19)](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) addresses the small alphabet. The [earlier data-structure comparisons](https://github.com/amcnamara/research-complexity/blob/556aa5abebecf05826f7e18f05a3813e5a9a3ab1/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/comparison.md) identify the missing systematic or word-size hypotheses. In particular [Clifford, Grønlund and Larsen, Theorem 3](https://arxiv.org/pdf/1504.01836v1#page=8) gives only linear order at cubic storage, polynomial field size and logarithmic words, and does not address arbitrary real cells.

The 31 December 2026 search combined local semantic and program records, the offline academic graph and primary public texts. Terms included additive relations and sparse linear queries, spanning by translates, bounded slice ranks and Littlewood–Offord rank partitions. The historical semantic shard reported staleness. Pinned original evidence was used for comparisons. Local coverage included S2AG CS v2 dated 10 November 2026, Crossref links from July 2026 and arXiv 316 with metadata through 29 December. Checks of references and citations under both preprint and publication identifiers for the concentration and tensor papers were incomplete. For example the concentration paper returned no local outgoing references. The Lee and Vrana–Zuiddam preprints lacked resolved local S2AG IDs and no journal versions were identified here. Earlier [TENSOR](https://github.com/amcnamara/research-complexity/blob/556aa5abebecf05826f7e18f05a3813e5a9a3ab1/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/comparison.md) and [CONSTRUCT](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/evidence.md) records give the additional search scope. Priority remains open.
