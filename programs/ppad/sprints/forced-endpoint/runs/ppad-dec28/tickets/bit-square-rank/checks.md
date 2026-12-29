# Handback on the square mixture rank question

**TENSOR · sharing · candidate · early wind-down.** The unrestricted alternative is **open**. I did not prove that every bank and tree has some admissible product with $`K/h\ge 2^{\delta r}`$ for fixed $`\delta>0`$. I did not find a sequence with subexponential opposite fractional rank on every product. The results below separate the two tests, give exact reductions and exclude several ways of realizing a cheap opposite witness.

## What the decision requires

Use the [selectable locality-two prints](../bit-common-weight/reduction.md#prints-and-admissible-choices) at `1393efb46855919ac440e17f813c1d6d000bf558`, with the [shared encoder](../bit-linear-bank/rectangles.md#shared-encoder) at `6117baad0c91dedea147bdefa071f52f1bb01af0` and [wiring](../bit-shared-transcripts/routing.md#masks-that-select-comparisons-after-any-cut) at `7a930354fed7352b06bd7f8dafb15929da95c900`. The proofs concern synthetic instances only. There are $r$ data sites and $`n=\Theta(r)`$ parameters. The full print, including names, has $`N=\Theta(r\log r)`$ bits. Each receiving wire and each shared product is charged once. The [strengthened encoder](offsets.md#physical-construction-for-simultaneous-ranks) uses $`O(n)`$ preprocessing wires, $`M'=O(n)`$ squares with $`2M'`$ incoming wires and $`M's`$ free final coefficients for $`s=\lceil n/(\log_2 n)^{1/3}\rceil`$. Nonuniform choices are fixed before evaluation. Complete trits alone choose later observations and the tree. The cut uses exact answers with arbitrary free completion.

* [The lift](compression.md) gives exact fractional minima using one common weight for reached support and an identity decomposition with separately chosen coefficients for the opposite test. The cost of the lift is at most $`3^s`$. The full reached diagonal set suffices to test a uniform opposite upper bound on each product. The support ratio needs optimization over all subsets. [Actual small ranks](examples.md) give best ratio two on a subset against $`8/7`$ on the full set under the same pins.
* [The group comparison](group.md) converts the full ternary extension into a single linear representation with an encoder and decoder. The exponential loss in passing back to Boolean words can be real. Coordinate column spaces already fail the cheap opposite test over any field.
* On one family satisfying [the polar bound](../bit-common-weight/stack.md#image-dimension-of-the-polar-map), all trees and linkages with $`k\ge r/4`$ active paths have $`(1+o(1))2^k3^{-s}`$ reached diagonals for each prescribed response. [Fixed differences](offsets.md) and [the correlation proof](bias.md) force near-full normalized rank for either pattern under the stated binary certificate condition. [Block ranks](mass.md) on exponentially many differences require large absolute coefficient sums for any putative cheap opposite witness. [Whole-word tests](views.md) allow arbitrary selected sets and arbitrary functions of several mixed linear observations. A small cover by those tests is an additional hypothesis.
* [The unrestricted complex comparison](scaling.md) forces exponential normalized rank on every set of $`2^{k-o(r)}`$ reached diagonals of that family. The positivity argument does not transfer to the field of four elements. [The final argument](flags.md) allows arbitrary common weights over four elements and proves near-full dimension after independent affine changes in growing blocks. The resulting enlargement can itself be exponential.

On every chosen square the scalar bit has binary rank at least $`K/h`$, regardless of the free mixed entries. A uniform subexponential opposite fractional cost would exclude the desired support savings by the complementary product inequality. Separate block factorizations need not fit one binary tree or one scalar on all the histories. No representation of all intermediate labels is required of a separator. Changing the physical implementation while preserving the replies preserves the matrices. Arbitrary redesign of the replies need not preserve the displayed bank properties. The explicit input itself admits a linear Boolean circuit on this family, so there is no unrestricted separation on the prints.

## Evidence and priority

I authored the preceding TENSOR work including the parent. Before comparison I predicted a negative answer via cheap opposite subspace representations on dense banks. That prediction remains unverified. The arguments are original deductions from the stated premises, with priority unresolved. For the fractional framework compare [Bukh and Cox, Section 2](https://arxiv.org/pdf/1802.00476v2#page=2) and [journal record](https://doi.org/10.1109/TIT.2018.2889108). The directed identity decomposition needs the shift reindexing in the lift. The scaling, differencing and filtration proofs identify their separate sources. Results for independent random edges, including [Gajulapalli, Theorems 1, 4 and 5](https://hexagonmath.org/pdf/2612.08210v1), do not apply to these correlated quadratic zero patterns. The support pattern here has a subexponential ternary filling by the row monomial count.

The local and program searches covered minimum rank, complementary fractional representations, phase cancellations, correlation, subspace scaling and tensor filtrations. The local history warned of staleness. The offline snapshot included S2AG CS from 10 November 2026, arXiv 316 through 25 December and partial Crossref mapping from July 2026. Preprint and publication searches had missing endpoints, including the filtration records. No exhaustive citation or edition check is claimed.

[Translate.lean](Translate.lean) checks the translation and compression identities. [Masks.lean](Masks.lean) checks the determinant selection and rank moment. The axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The applications, dimension counts, asymptotics and closure argument are hand proofs. [Finite checks](examples.md) report the exact counts from [finite.py](finite.py). These are small controls. Replay from the root using Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e -o pipefail
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-square-rank
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Translate Masks; do
    (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/$file.lean")
done
python3 -B "$ticket/finite.py"
node graph/github_math.cjs "$ticket"/*.md
```
