# The same rank bound survives joint choice of the odd cell

**PROOF · mass · candidate.** Yes, for the fixed partition and whole signed change rule of [the preceding converse (7)](../bit-logarithmic-helpers/cells.md) at `f1042abec81a545675a1af3423c3d1340807ba59`. Let $S$ count the first-link switches, $`K=\lceil\log_2 n\rceil`$ the allowed joint settings, and $r$ the rank of all affine readings. At absolute mass $`O(S)`$ the minimum rank in this model is

```math
\Theta\!\left(\frac{S}{K\log_2 K}\right)
=\Theta\!\left(\frac{n}{\log_2\log_2 n}\right).
```

The change in guarantee is the dependence of **both** the cell and its scalar on the one shared register. The lower bound even allows unbounded mass and arbitrary computation. The upper bound pays for every term and definition. I wrote the earlier affine, joint-setting and logarithmic-setting arguments and proposed this extension. I recorded that exposure and a prediction of the same lower bound before comparisons. The main adverse case was a choice among several cells sharing boundary wires, with none forced throughout a fiber of the affine readings.

## Exact restriction and proof

Fix any partition of first-link switches and comparison pairs, keeping pairs together. On every assignment of the original lifted bits evaluate all definitions consistently. Affine readings $L$ and a deterministic value $z$ with at most $K$ settings must specify an odd cell $i$ and a scalar multiplying its entire integer change $`D_i`$ to one. The signed change counts all local errors in that cell, including both signs and changes of two. The affine readings and register may depend on all original bits. There is no distribution, random choice or error allowance.

1. [Equations (4)–(7)](rank.md#parities-and-offers) reduce fixed readings to at most $K$ offers in total. Each offer specifies one cell and one odd integer. On a restriction to free crossing wires and targets the parity vectors attain every odd vector. They can still vary at fixed readings.
2. [Simultaneous avoidance (1)–(3)](avoidance.md) chooses one coordinate set $T$ for all translates of the joint reading and parity kernel. If every offered row has at least four times as many coordinates in $T$ as proposed totals, a product of linear factors has a nonzero top Walsh coefficient surviving restriction. A cut aligns signs, and Hall's theorem gives a term using distinct coordinates. Overlap is allowed.
3. At fixed readings discard the offers at even cells on each parity slice. Avoidance forces some odd cell among the rows with too few coordinates. These rows together have fewer than $`4K`$ incidences in $T$. Their projection misses the zero parity vector. [Equations (8) and (9)](rank.md#share-the-cost-across-all-readings) extract a binary functional supported on these rows and equal to one there on the fiber. The functionals span at most $`r+1`$ dimensions. A basis from them covers all cells by the unit parity witnesses. This pays for all boundary sizes together.
4. [Equations (10) and (11)](rank.md#large-individual-boundaries) handle large cells. At a unit witness fix just the other offered cells even. This costs at most $`K-1`$ further equations, and leaves a single possible cell. Apply the one-row estimate and pay for each original affine pivot at most twice. The previous entropy bound on switches per sweep then proves the stated rank.

## Matching witness and resource accounting

[The paired construction (12)–(17)](paired.md) uses the lifted generator at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`, the [port labelling](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7` and the [reciprocal masks](../bit-logarithmic-helpers/normalize.md#one-shared-output-and-one-reciprocal-expansion) from the preceding witness. Put $`k=\lfloor\log_2 K\rfloor`$ and $`b=2^{k-1}`$. Group the cells in pairs. The affine readings pick an odd group. The register gives its odd side, sign and magnitude index. Each term refines a single complete forbidden lifted pattern with path and register literals. One finite real list sums to one pointwise. This is the [substituted list model](../bit-joint-helpers/products.md#model) at `8add699f30d268900e5fb960ce4c8911220ca79c` with the additional rule (4).

| Resource | Bound for the common list |
|---|---|
| Absolute mass before collection | $`2\sum_{v,p}|e_v(p)|\le1024S+32M`$ for $`M=2^{\lceil\log_2(8n)\rceil}`$ positions |
| Affine rank | Exactly $`g-1`$ for $g$ pairs of cells in (12) |
| Joint register | $k$ bits, $`2b\le K`$ possible settings including the side |
| Complete definitions | $`O(S/\log_2 K)`$ binary gates and input incidences, depth $`O(\log n)`$ |
| Printed proof | $`O(SK)`$ terms, $`O(\log n)`$ literals each, $`O(SK\log_2^2 n)`$ bits including indices and rational coefficients |

The [single-source mass lower bound (4)](../bit-extensions/projection.md#a-lower-bound-even-with-unlimited-definitions) at `ca156a237ba4cadb85c7305259f6a6fc20a5845d` already makes linear mass optimal in order. The new bound concerns affine rank. Multiplying by a denominator changes the normalization. No integer-unit price or identity on incorrect helper rows is claimed.

## Verification coverage

This is a hand proof awaiting independent review. The [earlier independent check](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) concerns the unextended construction.

* [Coefficient.lean](Coefficient.lean) proves the two-incidence bound, Hall assignment and noncancellation in (3), given the retained supports, signs and row capacities after the cut. [Budget.lean](Budget.lean) proves the weighted coverage step of (9) from the support budgets, dimension bound and exposure of every coordinate. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for the seven printed declarations. The cut, identification and averaging of the Walsh coefficient, parity argument, projection and sweep bounds and the paired circuit remain hand arguments.
* [menus.py](menus.py) tests a signed triangle with five parallel edges per side. On eight affine fibers the coefficient for a triangle of representatives vanishes. The cut choice has coefficient $`-1/4`$ throughout. All 1,330 triples of individually attainable one-value offers can be simultaneously missed on their respective slices. On four cells with five wires and a paired target, it compares exact setting demands over 2,825 binary row spaces and 26,387 fibers. With rank two the best joint demand is four settings and no affine-only odd selection is possible. It checks the dual cover and isolation using a minimum offer set per fiber.
* [pair_replay.py](pair_replay.py) checks the pinned ancestor replay, generator and port layout. It evaluates all 16,384 odd-total boundary patterns for two four-position cells sharing a wire. Both sides attain each of $`-3,-1,1,3`$. On the [two complete inputs](paired.md#two-inputs-with-identical-readings) at $`n=129`$ the partition and all affine readings agree. Flipping that wire changes the chosen side and the total from $`-3`$ to $3$. At $3$ the local changes are $`2,2,-1,0`$. A separate scalar for the negative change would break the identity.
* For those inputs at 512 copies, $`S=11010048`$, rank is 1442047, mass is 4227512352 and there are 7045853264 terms. The binary implementation has 302826490 gates and depth 82. The replay uses one initial and one repeated physical copy, counting all equal zero copies and repeated tree nodes by multiplicity. It counts terms by lifted table type and evaluates the active path. It does not materialize billions of terms or enumerate all global inputs.

Run from the repository root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-cell"
python3 -B "$work/menus.py"
python3 -B "$work/pair_replay.py"
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Coefficient Budget
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$file.lean"
done
```

## Comparison and priority

For freely orientable edges with unit incidences, the change at a vertex is an out-degree up to a constant and sign. Akbari et al., author manuscript, [Theorem 9](https://tgt.ynu.ac.jp/ozeki/2016ADEOS.pdf#page=5) and [Theorem 16](https://tgt.ynu.ac.jp/ozeki/2016ADEOS.pdf#page=11) use a spanning bipartite subgraph to obtain the quarter-degree list bound. [Bradshaw et al., v2, Theorems 1.4–1.6](https://arxiv.org/pdf/2209.09107v2#page=3) discuss the Alon–Tarsi criterion, the quarter bound and stronger sufficient conditions. Deng and Zhu, v1, [Corollary 4](https://arxiv.org/pdf/2611.40501v1#page=2) and [Proposition 14](https://arxiv.org/pdf/2611.40501v1#page=9) give an orientation criterion and the polynomial proof for a spanning subgraph. These arguments address unrestricted choices of edge directions. Arbitrarily orienting discarded edges can violate the affine constraints here. We keep every coordinate in the polynomial, allow weighted private columns, and use the bipartite subgraph only to find a coefficient that survives on **every** translate. The rank argument further charges all possible choices at the same readings to one setting budget.

[O'Donnell, corrected v1, Proposition 3.12](https://arxiv.org/pdf/2105.10386v1#page=73) gives the affine Fourier identity. [Hong and Kung, STOC 1981, Theorem 4.1](https://www.eecs.harvard.edu/~htk/publication/1981-stoc-hong-kung.pdf#page=4) give a related butterfly volume bound using dominators. [Broder et al., JCSS 2000, (4)](https://www.eecs.harvard.edu/~michaelm/postscripts/jcss2000.pdf#page=3) give the minimum symmetry underlying the reciprocal masks. [Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) specify pointwise weighted weakening. Those individual tools and the paired witness's underlying batch and reciprocal ideas are prior here.

I searched published program records, local history, semantic and academic indexes and external sources for odd cells, joint registers, list-avoiding orientations, forbidden out-degrees, hyperplane covers, squarefree coefficients and affine restrictions. I sampled references and citing records under available arXiv and published identifiers, including `2209.09107`, `10.1007/s00493-024-00109-z` and `10.1002/jgt.22498`. Coverage included S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December and selected December OpenAlex updates. Local history reported staleness. A broader full-text search was incomplete. The Akbari record lacked outgoing references and the Deng–Zhu preprint had no resolved S2AG record. The locators use the linked versions, without assuming journal numbering agrees. Priority for the affine avoidance statement and joint rank argument remains open.

## Boundary of the implication

The [mass obligation](../../../../../../OBLIGATIONS.md) remains open. For general exact single-source lists the [previous estimate (15)](../bit-joint-helpers/settings.md#lower-estimate) is $`\Omega(S/(K^2\log_2^3(K+1)))`$ at linear mass. Independent source weights or combinations of cells need not provide the one whole change in (4). The new proof excludes a shortcut based solely on letting the shared register choose which odd cell to normalize. It leaves those other possibilities open.

An arbitrary Boolean separator has to return the promised colour on the supplied descriptions. It can reuse physical gates, merge same-colour answers and choose freely on mixed inputs. No conversion supplies an exact substituted identity on every lifted assignment, much less (4) with controlled rank and mass. A threshold sign alone does not fix the value to one. This theorem gives no necessary rank condition on arbitrary separators or consequence for unrestricted decision time.

The next distinct test is to allow a nonzero even total while retaining a single whole change. For instance, at a first-row switch with constant inputs one, fixing its two outputs to zero makes its change two throughout the fiber. It can then be offered with scalar $`1/2`$ despite even parity. The removal of even offers in (7) and isolation in (10) both need replacement. This is a local obstruction to the proof, leaving the global rank question in that variant unresolved.
