# A common list with arbitrary exclusions on each name

**BARRIER · uniform · candidate.** A deterministic polynomial list can vary its legal names enough to tolerate **arbitrary forbidden sets separately in each printed name field**, in addition to the previous joint affine predicates and positive record certificates. At least three quarters of the list are clean at every qualifying core. Conversely the list must have $`\Omega_\epsilon(Mk\log m)`$ copies in this product model. The larger syntax allowing an OR of two arbitrary name-set tests defeats the present construction.

## Quantified claim

Use the [canonical inputs, source convention and full promised-print measure](clock.md). Fix $`0\lt\epsilon\lt1`$, an integer $`d\gt1/\epsilon`$, and integers $`a\ge0,\ w\ge1`$ before constructing a list. For every sufficiently large $`n=2^b`$, put $`m=n^d`$, $k=m-n$ and $M=m^a$. The error set $E$ can be any subset of the **distinct promised prints** at locality three with

```math
|E|/B_m\le 2^{-\gamma m-m^\epsilon}.
```

At a promised dimension-$`n`$ core $X$ take the error fibre $`E_X=\{Y:X\otimes Y\in E\}`$ on ternary backgrounds with both maps zero at zero, the zero loop as their only mutual edge and the first three successor functions identically zero. All legal ordered names are allowed. Use the same fixed split, with the core first. Require the following structure at each core to which the conclusion is applied.

* There are at most $M$ terms. Each term is a conjunction of any number of Boolean predicates on at most $w$ affine binary forms apiece, using arbitrary printed name bits and truth slots jointly. In addition, each of the $6k$ background name fields may have an **arbitrary set of excluded absolute names** for that term. Avoidance of all these sets is part of the conjunction. Excluding single constants repeatedly gives exactly this syntax.
* Every $`Y\in E_X`$ satisfies some term and has at most $n$ complete background records such that every background in the slice matching those records and satisfying that term is in $`E_X`$. Records can vary even within the term. The proof needs this at listed errors only, but the implication must hold throughout the agreeing part of the full slice.

The same list works simultaneously for all such fibres. The error set, terms and forbidden sets can depend on the list and the full core, including the readout. The printer uses none of them. Good indices need not be the same across cores. There is no advice dependent on length.

## Why changing the printer matters

The [previous list](../bit-variable-names/scope.md#adverse-conditions) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5` exposes a common sparse alphabet. One conjunction requiring each first name to lie in it suffices to mark the entire list. Varying a small alphabet across seeds alone can also fail by [the support bound](adverse.md#a-necessary-spread-within-a-print).

Here the [printer](printer.md) uses a small fixed set of anchors and a larger middle layer chosen anew from many translated affine subspaces. Middle positions read anchors. Other positions outside the anchors read the middle layer. This keeps every dependency closure small while letting most records read names from across the legal range. It also gives a unique background loop for **every** setting of the index and free truth bits. The truth prefix distinguishes all seeds even when different catalogs give identical names.

For a fixed term let $`\lambda`$ be the sum of its forbidden-set sizes divided by $m$. With $`z=2^{\lfloor b/100\rfloor}`$ the proof has two parts.

1. **Large exclusions.** For $`\lambda\ge z^{12}`$ the [moment estimate](exclusions.md) bounds the fraction of seeds avoiding all exclusions by $`o(1/M)`$. Conditional on a single translated subspace, we bound how much of its exclusion weight can fall on rows in the rest of the middle layer. This accounts for overlap between subspaces and dependence between output positions and available names.
2. **Small exclusions.** For $`\lambda\lt z^{12}`$ use the [joint rank argument](partition.md) on the affine predicates alone. At an early acceptance keep a bounded number of selector records, the certificate, rows with many exclusions and labels forbidden in many places. Close these positions under both maps. The [basis and completion argument](completion.md) preserves the path equations with legal bit choices in a few more records. A [loop count with distinct exclusion lists](loops.md) supplies the free block, including when self-reference is forbidden. One targeted accepting hit would then force a fraction at least $`2^{-\gamma m-O_{a,w,d}(n\log m)}`$ of errors, over budget. The exceptional selectors and late affine regions together cost at most $`1/(4M)`$ of the list for this term.

Sum over terms that can actually certify an error. The list size is exactly $`J_{\star}=A2^{Ge}(Q-1)I_t`$ with parameters and accepted coefficient count in [the distinctness proof](printer.md#distinct-prints-and-the-inner-sample). For each copy the printer charges $`m+1+2m(2+3(\log_2 m+1)+8)`$ bits, including every core row and ordered name. [The all-input clock](clock.md#cost-of-one-uniform-list) includes rejection, field preparation, masks, copying, every call and the majority. It is polynomial with large fixed exponents.

Under the cited candidate canonical comparison, the same frequency and structure eventually for one polynomial-clock computation at all normalized side cores imply a **uniform separator of the canonical End-of-Line pair**. The linear dimension is rounded up to a power of two with one fixed cutoff, charging the entire instance and circuit. An exact separator gives the converse via empty errors. No computation meeting the premises is provided. The [uniform obligation](../../../../../../OBLIGATIONS.md) remains open because running time alone has not implied either error premise.

## Limits and next decision

The [grouping obstruction](adverse.md#a-necessary-list-length) applies to every list on the indicated product split, including lists with repeated names, repeated prints or different core encodings. For $`f=\lceil m^\epsilon\rceil`$, length at most

```math
k\ln(k/(2f))\big/\big(-\ln(1-1/(2M))\big)
```

allows $M$ rectangles to mark at least half. The same markings meet the budget even after union over all cores. [A second obstruction](adverse.md#failure-if-two-membership-tests-can-be-joined) detects the present layers if one can join arbitrary membership tests on two fields. The first bound concerns a class of lists, the second this construction. Neither excludes arbitrary uniform algorithms or establishes that any computation has precisely the marked errors.

**Next decision.** Can a printer survive clauses combining two single-name membership tests? A first test is the universal condition that every position ever read has its first successor name in the fixed anchor set. The two-layer construction satisfies it. More levels would have to preserve the count after closing pinned positions.

## Exposure and comparisons

I authored the parent construction and its fixed-pool failure. At starting revision `1810e73fdce1ab936d77a7c1bc9b57b61c426e74`, before comparisons I predicted a small-support obstruction by random forbidden sets and recorded broad use of positions as the rival. I then recorded the bounded-depth alternative, the squared-likelihood count with cross-wired guards, the varying catalog and the independent grouping test before their respective trials. The positive construction uses more positions than the small-support obstruction permits. The grouping argument adds a separate length bound.

* [Linial, Luby, Saks and Zuckerman, 1997, abstract](https://www.cs.utexas.edu/~diz/pubs/llsz.pdf#page=3), [conference version](https://doi.org/10.1145/167088.167166), [journal record](https://doi.org/10.1007/BF01200907), address hitting large combinatorial rectangles. [Bhaskara, Desai and Srinivasan, v1, Theorems 1.1 and 2.5](https://arxiv.org/pdf/1211.3439v1#page=3), [journal version](https://doi.org/10.4086/toc.2013.v009a013), describe polynomial hitting sets for shapes and the rectangle antecedent. Here the needed estimate bounds the *fraction* remaining in a small rectangle when the sampler must print valid loop products and also face affine predicates and local pins. A single hit in a large rectangle does not give that implication.
* [Schmidt, Siegel and Srinivasan](https://doi.org/10.1137/S089548019223872X) establish concentration under limited independence. [Skorski, Theorem 1](https://arxiv.org/pdf/2209.01587#page=2), [conference version](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2022.15), gives sharper moment estimates. We prove the weaker fixed-order estimate used here from expansion. The [inner sampling principle](https://johanhastad.se/almostindep.pdf#page=7) is Alon, Goldreich, Håstad and Peralta, Construction 1 and Proposition 1, with the parent's omission of zero and an explicit trial cost for the [field issue](https://www.csc.kth.se/~johanh/almostindepadd.pdf#page=1). [Forbes and Guruswami, Definition 2.4](https://arxiv.org/pdf/1411.7455#page=5) give the related rank-preservation notion. Here we use record selectors so within-record dependence is allowed.
* [Pudlák, Definition 8 and Lemma 5.5](https://arxiv.org/pdf/1601.01487v2#page=26) supplies the canonical pair framework. The local normalization, promised count and reverse comparison remain the separate internal premises pinned in [the clock and measure](clock.md). No external result on these constrained error fibres is assumed.

I used semantic and literal discovery in the programs, local and paper indexes, then academic title searches on rectangles and limited independence. I checked references and citations under the two Linial et al. publication identifiers, the Bhaskara et al. and Skorski preprint and publication identifiers, the Schmidt et al. journal DOI, both Alon et al. DOIs and both identifiers for the rank and pair comparisons. The local shard was flagged stale. S2AG CS v2 dated 2026-11-10 covers CS citing work from 2020, arXiv metadata ran through 2026-12-25 and Crossref to arXiv used a July 2026 snapshot with selected updates. The Linial et al. journal and rank-condenser conference identifiers lacked resolved local records. Several reference lists were empty. I inspected primary statements, with the Schmidt et al. comparison at abstract level. Edition equivalence and comprehensive coverage of rectangle discrepancy and random local maps remain unresolved. Priority is open.

## Author checks and replay

* [loops.py](loops.py) checks 7,876 likelihood estimates through dimension eight and 138,368 guard assignments, eliminating 1,138 nonzero base tails. [catalog.py](catalog.py) checks a catalog with actual overlaps, 512 dependency closures and all 65,280 translated entries for a small-field coverage test.
* [choices.py](choices.py) checks 512 conditional selector triples, eight moment comparisons, 23,808 distinct truth prefixes and 279 permitted bit toggles. [groups.py](groups.py) tests reuse and the rectangular cover on 1,214 indices, exact avoidance on 17 support sizes and the two-field adverse count through five labels. Small parameters test the component calculations separately from the eventual inequalities.
* [Guards.lean](Guards.lean) checks cross-wired elimination given coverage and the squared contraction inequality. [Supply.lean](Supply.lean) checks legal bit pairs and the bound on closing a set of positions. Lean 4.19.0 at trust zero reports no axioms for `guard` and only `propext`, `Classical.choice` and `Quot.sound` for the others. Concentration, the loop expectation, full constructions, asymptotic rates, inherited premises and clock are hand arguments. No independent verification is claimed.

Replay from the repository root with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-name-exclusions
T="$PWD/$D"
for f in loops catalog choices groups; do
  python3 -B "$D/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Guards Supply; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean")
done
node graph/github_math.cjs "$D/"*.md
node --test graph/test_markdown_math.cjs
```
