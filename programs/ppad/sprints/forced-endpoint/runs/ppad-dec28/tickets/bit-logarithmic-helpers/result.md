# A logarithmic setting budget beats the reciprocal rank bound

**PROOF · mass · candidate counterexample.** The proposed $`\Omega(S/K)`$ lower bound is false for $`K=\lceil\log_2 n\rceil`$ shared settings. There is one exact substituted list of absolute mass $`O(S)`$ with affine rank $`O(S/(K\log_2 K))=o(S/K)`$. Here $S$ is the number of first-link switches of the lifted count chain. The saving is a factor of $`\log_2 K`$ over the [previous construction (16)](../bit-joint-helpers/settings.md#a-single-list-attaining-a-reciprocal-saving) at `8add699f30d268900e5fb960ce4c8911220ca79c`.

I wrote the preceding joint-setting and earlier affine and extension arguments. I recorded this exposure before comparisons and predicted that the reciprocal lower bound would hold. The failure was treating the cost of locating an odd part of the chain as if it had to reflect the number of switches inside it. The signed change across a whole part is bounded by the number of entering positions even when it spans many rows.

## Construction and price

[The common list (1)–(6)](normalize.md) permits every original input, including arbitrary inconsistent wire values, and evaluates the helper definitions consistently. Each term fixes one actual lifted clause violation. The witness uses only the first link. Other links need no promise. There is no distributional error or random choice.

1. Set $`b=2^{\lfloor\log_2 K\rfloor}`$. Partition the switch network into batches on $b$ positions across up to $`\log_2 b`$ successive directions. One binary tree of affine parity tests selects an odd batch. Its signed integer change $D$ telescopes through all interior rows, including count changes of two.
2. The single shared output gives the sign and index $`i=(|D|-1)/2`$. There are at most $b$ settings. A fixed expansion of $`1/(2i+1)`$ uses nonnegative coefficients of total weight one on conjunctions fixing subsets of the index bits to zero. It avoids the harmonic sum from paying for one disjoint test per magnitude. One sign literal handles the sign of $D$.
3. Every local signed change in the selected batch has the same multiplier $`1/D`$. Printed terms for every other batch vanish by their path literals. One fixed real list therefore gives exactly one.

| Cost under consistent substitution | Witness at logarithmic $K$ |
|---|---|
| Absolute coefficient mass before collection | At most $`1024S+32M`$ for $`M=2^{\lceil\log_2(8n)\rceil}`$ positions |
| Rank of all affine readings | $`O(S/(K\log_2 K))=O(n/\log_2\log_2 n)`$ |
| Exposed nonlinear register | $`\lfloor\log_2 K\rfloor`$ bits, one joint value for the entire list |
| Definition circuit | $`O(S/\log_2 K)`$ binary gates and input incidences, depth $`O(\log n)`$ |
| Printed proof | $`O(SK)`$ terms, $`O(\log n)`$ literals per term, $`O(SK\log_2^2 n)`$ indexed bits including rational coefficients |

The absolute mass is optimal in order by the [single-source lower bound (4)](../bit-extensions/projection.md#a-lower-bound-even-with-unlimited-definitions) at `ca156a237ba4cadb85c7305259f6a6fc20a5845d`. The rank for general lists remains open. Rational coefficients are important here. Multiplying through by the common denominator would change the identity and mass. This gives no matching integer-unit count or proof on arbitrary incorrect helper rows.

## Where a converse does hold

[The restricted theorem (7)–(11)](cells.md) gives matching rank $`\Omega(S/(K\log_2 K))`$ for any fixed partition of the first-link steps keeping comparison pairs together, when affine readings select an odd cell and the entire cell's integer change is multiplied by a scalar depending on those readings and the joint setting. Extra affine signals, arbitrary partitions and unrestricted computation of that scalar are allowed. On one affine fiber the cell total can take at most $K$ values. Isolating a maximal-degree Walsh coefficient forces its number of boundary coordinates to be small up to a local rank cost. Each pivot can appear at most twice. Forward path entropy bounds the number of switches supported by such a boundary.

The [earlier general estimate (15)](../bit-joint-helpers/settings.md#lower-estimate) still gives the candidate lower bound $`\Omega(S/(K^2\log_2^3(K+1)))`$ at this scale. A general list may mix different sources with unrelated coefficients or use its output to choose the region. The hypotheses of (7) need not hold. [Cut and overlap tests](stress.md) distinguish a sparse physical boundary from a sparse cut in the older covariance calculation and check dependence on a single register.

## Verification and replay

This is a hand proof with partial formal coverage, awaiting independent review. The [previous independent review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) covers the unextended construction. The new upper bound uses the [pinned port labelling](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7` and the generator at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`. It is independent of the earlier analytic lower bounds.

* [Normalize.lean](Normalize.lean) proves the finite permutation symmetry, compression to masks, nonnegativity, unit mass, reciprocal identity, normalization given a common sign and total, and the two-sign absolute charge. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all ten printed declarations. The binary block sizes, circuit, boundary cancellation and converse are hand arguments.
* [replay.py](replay.py) checks the two pinned generator files, every lifted valuation of six local table types, exact coefficients through $`b=1024`$, all permutations through $`b=8`$, and 200 odd pairs of leaf weights through $`b=16`$. It evaluates binary gates on fixed original bits, checks the path literals against the root register, verifies incidence connectivity and totals the printed costs by table multiplicity. It does not enumerate all global lifted assignments.
* At $`n=9`$ with all 512 copies, $`S=425984`$, rank is 114719, mass is 163556256 and there are 272593744 terms before collection. The replay uses 11701213 binary gates at depth 67. A separate one-copy control at $`n=129`$ selects $`D=-5`$.
* [controls.py](controls.py) checks the two adjacent batches on 16,384 odd boundary choices, one lifted source repeated through multiplicity four, 78,432 weighted fibers for all 374 spaces on five coordinates and all 4,095 nonempty switch subsets in one three-direction sweep.

Run from the root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-logarithmic-helpers"
python3 -B "$work/replay.py"
python3 -B "$work/controls.py"
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Normalize.lean"
```

## Comparisons and priority

[Broder, Charikar, Frieze and Mitzenmacher, JCSS 2000, (4)](https://www.eecs.harvard.edu/~michaelm/postscripts/jcss2000.pdf#page=3) state the min-wise symmetry used for (4). Here the full permutation set suffices. Grouping by which blocks precede one token produces the common zero-literal masks. [Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) specify the pointwise weighted weakening convention. [Filmus et al., ITCS 2024, Theorem 3.11 and Proposition 3.12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.48/LIPIcs.ITCS.2024.48.pdf#page=13) give a parity proof and affine partition route for Tseitin. The cost here concerns absolute real mass, a joint span and one substituted register.

[O'Donnell, corrected v1, Proposition 3.12](https://arxiv.org/pdf/2105.10386v1#page=73) gives the affine subspace Fourier identity behind (9). [Hong and Kung, STOC 1981, Theorem 4.1 and proof](https://www.eecs.harvard.edu/~htk/publication/1981-stoc-hong-kung.pdf#page=4) give the analogous size bound in terms of a dominator set for the FFT graph. We use an elementary two-sided flow count within a single sweep. No priority is claimed for min-wise symmetry, Fourier restriction or the butterfly volume estimate.

I searched the published program records, local history, semantic and academic indexes and public papers for joint settings, reciprocal weights, weighted hitting, affine restrictions, min-wise permutations and butterfly boundaries. I sampled references and citations under preprint and published identifiers where available. Coverage included S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December and selected OpenAlex updates of 26 December. Local history and DOI vectors reported staleness. The JCSS and ITCS identifiers and December hitting preprint lacked S2AG matches, and the FFT and book records had incomplete references. The primary statements above were checked directly. Priority of the combination and restricted converse remains open.

## Consequence for a separator transfer

The [mass obligation](../../../../../../OBLIGATIONS.md) remains open. This rules out any strategy that needs the proposed rank obstruction from absolute mass, logarithmic range and exact substitution alone. Even a conversion delivering $`O(S)`$ mass and $`o(S/K)`$ rank in this model would be consistent with the witness. An arbitrary separator has only a colour agreement requirement on promised descriptions, can merge sources and is free on mixed inputs. There is no derivation of one normalized single-source list on every lifted assignment from that requirement. A threshold vote likewise gives no fixed normalization. This result imposes no necessary condition on arbitrary Boolean separators.

The first independent test should compare the common-register truth table with (4) and (5) when several overlapping changes of both signs occur. A distinct next decision is whether the order in (8) survives if the joint output may also select the cell. That removes the forced affine fiber in (10) while retaining a falsifiable restriction on source weights.
