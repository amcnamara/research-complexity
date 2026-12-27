# Verification, provenance and remaining test

This is a candidate for the local obligation. The [depth bounds](result.md), [isolation limits](degree.md), [threshold construction](support.md) and [encoder charges](gates.md) are hand arguments. Neither an independent check of this extension nor a priority determination is available.

## Attribution and comparison

* The supervisor proposed the submask cube, linear isolation, degree comparison and simultaneous deletions from a minimal rejecting support. The [previous LOCAL transfer](https://github.com/amcnamara/research-complexity/blob/8d2c5199d2bb239e643176c0c4353a743c1bcb76/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-length/encoding.md) compresses **distinct** lists. Its zero-table radius alone gives too few flags here. The present proof minimizes inside a short address block and uses the [FIBER description count](https://github.com/amcnamara/research-complexity/blob/6834c6d366f40fe5f3cc71faa2977f30c83aca84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber/rows.md). No approximation guarantee is used.
* [Chistopolskaya and Podolskii, arXiv v2, p. 2](https://arxiv.org/pdf/1810.08668v2#page=2) record the binary degree bound for parity decision trees. The odd-support count is the usual minimum-weight argument for the dual of a binary Reed–Muller code. For the stronger quantitative estimate, the full degree forces a shattered projection. The low-weight ball then preserves independence of many monomials on the colliding side.
* [Moran and Rashtchian, Lemma 3.1 and Theorem 3.2](https://arxiv.org/pdf/1511.08245v3#page=8) give the shattered-set spanning argument and a basis via shifting. See also the [MFCS proceedings](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2016.70). For a prescribed list we give the direct greedy basis proof and apply the [classical cube edge bound, Theorem 1](https://arxiv.org/pdf/1909.10435#page=2) to its determinant degree.
* [Golovnev et al., ICALP 2019, Theorem 2.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol132-icalp2019/LIPIcs.ICALP.2019.66/LIPIcs.ICALP.2019.66.pdf#page=5) state a Lupanov estimate for fixed bias. The address block requires every smaller weight as well. The explicit sharing argument counts the minterms, precomputed ORs, row combinations and block test in the paid basis.
* [Murray and Williams, Theorem 1.3](https://theoryofcomputing.org/articles/v013a004/v013a004.pdf#page=4) consider reductions from parity with a uniform random-access time charge. Here even a dense parity costs one query and the chosen table is nonuniform. [Kutin's collision lower bound](https://theoryofcomputing.org/articles/v001a003/) concerns quantum queries and approximate polynomials. Here the relevant degree is exact over the binary field.

The 27 December UTC search covered published program records and history, lexical and semantic matches, the offline academic graph, web searches and primary texts. Terms included parity decision trees, element distinctness, collision, binary degree, shattered monomials, sparse function synthesis and local MCSP reductions. Historical vectors were stale. The local S2AG CS v2 snapshot was dated 10 November 2026, with citing years from 2020 and abstracts from 2018. The arXiv feed covered changes through 25 December and Crossref to arXiv through July 2026. Incoming and outgoing S2AG counts were $`6/0`$ for arXiv `1810.08668`, $`5/0`$ for the merged arXiv and proceedings records of Moran and Rashtchian and $`28/0`$ for the ICALP DOI. Up to three incoming records were sampled for the first and two each for the others. No separate parity-paper DOI was matched locally. Missing outgoing edges limit coverage. These comparisons leave priority open.

## Formal scope

Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checks six declarations. All six axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

* [Odd.lean](Odd.lean) proves `Reverse.min_card` and `Reverse.odd_image`. The projection counts must be even below the stated order and one output must have odd multiplicity.
* [Ball.lean](Ball.lean) proves `Reverse.Ball.witness` and `Reverse.Ball.collision_bound`. Polynomials are finite sets of squarefree monomials. The count assumes an onto projection, inclusion of the images of all inputs below the weight cutoff and a representation below that degree for every sum of the selected monomials after composition.
* [Support.lean](Support.lean) proves `Reverse.minimal` and `Reverse.remove_flags`. The premises supply a rejected support in the block and acceptance throughout the claimed radius. Simultaneous deletions work for every injective placement.

The affine geometry, degree computation, passage to a shattered projection, pullback degree, counting and synthesis premises, encoding, gate bounds and asymptotics remain outside these formal checks.

## Finite tests

[checks.py](checks.py) uses deterministic enumeration and integer arithmetic. Small instances test the mechanisms, including cases outside the asymptotic hypotheses.

| Test | Outcome |
|---|---|
| Binary Möbius transform of distinctness for $`w=1,2`$ | Degrees $2$ and $8$ with $4$ and $672$ top terms respectively. Minimum term degrees $1$ and $3$ |
| Submask cubes for $`1\le w\le3`$ and bases for every four-element set of four-bit labels | One survivor per cube. Of $1820$ bases, $1440$ have total degree $3$ and $380$ have degree $4$ |
| All nonempty families of four-bit outputs and all nonempty subsets of nonzero differences | $65535$ odd-support tests and $32767$ linear isolations passed |
| All onto maps from three bits to two, all four ball radii | $163296$ cases preserved independence for all monomials whose pullbacks met the degree limit |
| Every nonempty rejection family on four positions accepting weights zero and one | $2047$ families and $8320$ deletion patterns including empty. Rejecting just `1111` and `0011` shows why single deletions from `1111` alone prove too little |
| All internal and cross-group flags for one through five groups, with one spare slot beyond the group count per group | All $33866$ patterns realized. A further $729$ assignments checked adjacent tests with repeated labels |
| [Cofactor partition test](https://github.com/amcnamara/research-complexity/blob/8d2c5199d2bb239e643176c0c4353a743c1bcb76/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-length/checks.py) applied to colliding lists on three three-bit words | All $21147$ partitions passed the general bound and the two-whole-words implication. Only the singleton partition failed the stronger bound without its premises. The identity at $`w=2`$ also fails that strengthening on the actual alphabet schedule |
| $`n=2^\ell`$ with $`128\le\ell\le512`$ and $`\ell=16384,32768,65536`$ | All $388$ description, block, synthesis and flag budgets passed using integer upper estimates |

For the component test, the message on a block of bits must distinguish different functions of the other bits obtained by fixing that block. Consequently counting tuples of such functions on colliding inputs lower bounds $K$ for any collection of component messages.

Run from the repository root with Python 3.14, the pinned Lean toolchain and the indicated sibling mathlib build.

```sh
D=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-reverse
python3 -B "$D/checks.py"
export LEAN_PATH="$(python3 -B -c 'from pathlib import Path; print(":".join(str(p.resolve()) for p in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if p.is_dir()))')"
for file in Odd Ball Support; do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -t0 -DwarningAsError=true "$D/$file.lean"
done
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** The order of the number of independent OR inputs at this threshold is settled by the description count and the block construction. To narrow the depth gap, test whether a family of $`O(w^2\log w)`$ local outputs that is constant on distinct lists can detect every collision with smaller depth than grouped flags. The general lower bound also allows many distinct-side images. Improving just the dimension of a single isolated point cannot close the gap.
