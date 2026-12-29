# How many shared Boolean outputs can reduce the rank?

**PROOF · mass · candidate.** Two arbitrary Boolean outputs still require linear affine rank at linear mass on the lifted switched count chain, even when both depend on the entire input and all their uses are correlated. In fact the minimum rank at mass $`O(S)`$ is $`\Theta(S)`$ for **every fixed number** of joint settings. Here $S$ counts the switches of the first link. Rank $`o(S)`$ at this mass becomes possible exactly when the available number $`K(n)`$ of joint settings tends to infinity. No particular rate of divergence is required.

This is about [exact substitution](products.md#model). One finite real list must sum to one on every lifted assignment, with all definitions evaluated consistently on that assignment. Each term fixes a complete forbidden lifted pattern in any link, including count changes of two. It can refine this source by any ordinary literals, affine literals of total joint rank $r$ and tests on the common output. The lower bound lets each term specify an arbitrary subset of settings. It charges absolute coefficient mass $A$ once for the list, even if a term contributes to several frozen sums. It gives the selector unlimited computation, with no randomness or approximation. The [upper witness](settings.md#group-and-select) uses only output literals and separately prices gates, input incidences, depth and literal occurrences. No claim about paying for incorrect gate rows is needed.

## Quantitative comparison

I wrote the [preceding one-output proof](../bit-single-helper/result.md) at `28ddc5061b9775a7f37614708728bebc9f3611ac` and the earlier affine and extension arguments. I recorded this exposure before comparisons. I predicted linear rank for every fixed $K$ and tested whether many weak changes acting together at a clipping threshold could evade the cost. Three settings are already outside the preceding estimate. Two output bits allow four settings.

Freezing one of two output bits gives two sums $`P,Q`$ that may still read the other bit. The identity $`P+Q-PQ=1`$ eliminates the frozen choice at mass at most $`2A+A^2`$. One keeps one source in each product and refines it by all remaining literals. The [one-output estimate](../bit-single-helper/selector.md#why-one-factor-cannot-amplify-the-other-for-free) at that polynomial mass gives only $`\Omega(S/(\log n\log\log n))`$ for linear starting mass. The new test recovers the full factor $`\log n\log\log n`$.

* At linear mass, [estimates (15) and (16)](settings.md) give a lower bound $`\Omega(S/(K^2\log_2^3(K+1)))`$ when $`K\log_2(K+1)=o(n)`$ and an upper bound $`O(S/K)`$ for any $K$. A bounded subsequence precludes sublinear rank along the full sequence.
* At $`A\le S2^{Cd}`$, for fixed $`C\ge0`$, $`d\ge1`$ and $`K(d+\log_2(K+1))=o(n)`$, the lower bound is (15). The construction uses mass $`S2^{O(d)}`$. With this convention on the exponent, the rank orders match at $`\Theta(S/(Kd\log_2(d+2)))`$ for fixed $K$, and also when $`d\ge K\log_2^2(K+1)`$ and $`Kd=o(n)`$.
* The construction groups batches of switches into groups of at most $K$. Parities of left children in one fixed tree select an odd group. The common unrestricted output gives just the offset of an odd batch in that group. Each step fixes a real failure when it contributes. Signed differences telescope in the single selected batch. With $G$ batches the rank is at most $`\lceil G/K\rceil-1`$ and the output fits in $`\lceil\log_2\min(K,G)\rceil`$ bits. The [definitions](settings.md#charge-the-common-definitions) cost $`O(dG)`$ binary gates and incidences, with depth $`O(\log n)`$.

For very large ranges there is also the [earlier hardwiring bound (2)](../bit-extensions/projection.md#three-elimination-tests). Fixing values of a basis determines every affine reading. Including the unrestricted output gives at most $`K2^r`$ settings, each leaving ordinary terms of mass at most $A$. The same expansion yields $`1+L_0\le(1+A)^{K2^r}`$ for the original minimum $`L_0`$. As $`L_0\ge2^{\Omega(n)}`$, at linear mass $`K2^r=\Omega(n/\log_2 n)`$. For example this still gives a logarithmic rank lower bound for $`K=\lceil n^{3/4}\rceil`$, where (15) alone gives less than one.

## Why higher products work

A direct product estimate from first differences of a clipped mean fails already for three scalar perturbations. Take $`g(x)=\min(1,\max(0,x+1/2))`$ at one, and steps $`-1/2,u,-u`$ with $`0\lt u\lt1/8`$. The third forward difference is $u$. With a fourth step $u$ the fourth difference is $`-u`$. The products of the step lengths are only $`u^2/2`$ and $`u^3/2`$. This tests the abstract inference from individual bounds. It does not assert realization of these additive steps by a particular system of signs.

1. [The distance lemma (1)](diameter.md) enlarges a projected space of affine masks so that each inclusion-minimal nonempty support has small diameter in a distance defined by covariances. The original rank controls both the total off-diagonal weight and the number of coordinates in short words. The proof compares a split of a minimal support with the gap of two cosets. It orders both sides from a cut outwards so that only a controlled number of fields have been reversed at each mixed change.
2. [The common test](products.md#one-distance-and-one-representative-rule) uses a unique nearest word in this enlarged space. Every ordinary factor exterior to the chosen windows permits a signed subtraction. If the mixed difference survives, **each** such factor changes the test somewhere. Switching a minimal piece of the difference between two optimal words connects that factor to the window, proving [the individual charge (12)](products.md#which-perturbations-can-change-the-test).
3. [The product estimate (13)](products.md#products-with-overlapping-refinements) counts the union of occupied physical sites. An occupied site gives only one pair-parity equation even if all factors reuse it. The same union bounds every movement of a representative. The hard cutoff sees the original frequency throughout the subtractions. A single choice of windows works for the entire expanded identity.

## A correlated example requiring every setting

Use the [linear batch list](../bit-affine-budget/batches.md) with two positions per batch for $`B=1`$ of mass $`A_B`$. As in the [two-setting control](../bit-single-helper/result.md#a-selector-for-which-both-frozen-sums-fail), take aligned switches at a first-link copy boundary. Let $Z$ indicate a rise from count zero to two and $V$ a fall from two to zero. They share the middle pair and can occur together with zero net change. Let $w$ be a spare original bit outside those six sites.

With four settings put $`z=2Z+V`$. With three put $`z=\min(2,2Z+V)`$. The setting indicators are given in order by

```math
(I_0,I_1,I_2,I_3)=(B-Z-V+ZV,\ V-ZV,\ Z-ZV,\ ZV)
```

for four, merging the last two to $Z$ for three. For each setting $a$, include

```math
F_a=B+(B-I_a)(1-2w)
```

with the corresponding output literals. Each occurrence of $Z$ or $V$ uses 16 lifted forbidden patterns, and $`ZV`$ uses 64 refinements retaining one source. Use two opposite signed literals for $`1-2w`$. After simplifying the baseline coefficients the common mass is at most $`K(3A_B+192)`$ with the same affine rank as the baseline. Six XOR decodes, a shared AND of the two middle values, two NOR tests of the outer pairs and two final AND gates give both outputs with 11 binary gates at depth three. For three settings the low bit is $`V\land\neg Z`$, adding one binary truth table and a layer. These definitions take two input incidences per gate. Each copy uses two output literals and at most one spare-bit literal beyond its source and refinement.

| Settings | Lifts per setting in order, before the spare bit |
|---|---|
| 3 | 3648, 192, 256 |
| 4 | 3648, 192, 192, 64 |

At $`w=1`$ the frozen values form the unit vector at $z$. At $`w=0`$ they equal two everywhere except for one at $z$. Every setting is essential for this list. A fixed linear combination equal to one would need every coefficient to equal one by the first case and would give $`2K-1`$ in the second. This example tests the role of correlation. The baseline itself already supplies an identity.

## Verification and replay

The [independent review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) concerns the unextended construction. This candidate uses the earlier [activity law](../bit-even-violations/activities.md) and [window fold](../bit-even-violations/fold.md) at `b769f6445c7f50a804bccb5646451211723359c2`, and [comparison (1)](../bit-single-helper/correlation.md#comparison-for-arbitrary-signs) at `9059467c24fbe6e7ec10a0ae4a7d77586b06d515`.

* [Tilt.lean](Tilt.lean) proves the quadratic tilt calculation and transitivity inequality given the sampled bounds. [Exchange.lean](Exchange.lean) proves extraction of a minimal toggle, localization by strict optimality, the changed-edge implication in each direction and the resulting mixed charge. [Subtract.lean](Subtract.lean) proves the exterior subtraction from zero sums on the fibers forgetting each exterior mask and the exact factor $`2^d`$ in the count given independent parity flips at $d$ distinct sites. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` on all eleven printed declarations. Establishing the analytic hypotheses, the diameter estimate, their instantiation on the switched chain, the signed moment estimates and the final resource bounds still require the hand proofs.
* [checks.py](checks.py) verifies the table and both spare-bit values, the clipping example at 17 scales, all 67 binary subspaces on four coordinates and all 12,240 changed ordered pairs of nearest words on that cube. Its rational field uses $`\exp(-\beta/2)=4/5`$ outside the small-field estimates as a stress test for ratio monotonicity, adjunction and covariance inequalities. It checks 4,288 ordered triples and makes nine adjunctions across the spaces.
* A separate two-site test uses a forbidden lift of a deterministic raw zero, with optional refinement on the second site. All nonempty subtractions vanish separately in 40 sums with up to four factors. There are 1,542 nonzero mixed differences. Identical factors on one site retain exactly half the absolute Fourier weight at every tested multiplicity. This isolates the cancellation and counting steps from the choice of the signed law.
* A replay on abstract odd discrepancy words up to length eleven checks 45,152 grouped cases, including ragged groups, all permitted local offsets in the tested lists and 1,863 selected negative units. It tests the tree and telescope after the discrepancy reduction. The integer and rational bounds are checked at 4,096 parameter pairs and three physical sizes per pair.

Run from the repository root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-helpers"
python3 -B "$work/checks.py"
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Tilt Exchange Subtract
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$file.lean"
done
```

## Comparisons and priority

[Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the pointwise weighted weakening convention over their specified coefficient domains. [Filmus et al., ITCS 2024, Theorem 3.11 and Proposition 3.12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.48/LIPIcs.ITCS.2024.48.pdf#page=13) relate parity proofs and affine partitions for Tseitin. Here the quantity is real absolute mass at a common rank with a joint selector. [Abdesselam, v2, (1) and duplication, pp. 4–5](https://arxiv.org/pdf/2207.07603v2#page=4) gives the coefficientwise Griffiths–Kelly–Sherman comparison underlying the signed-field calculation.

[Gurjar and Vishnoi, v3, Fact 3.1](https://arxiv.org/pdf/1807.05164v3#page=9) give the binary circuit decomposition for symmetric differences of circuits. The elementary removal argument here applies to any vector in a binary space. [Their Theorem 1.1](https://arxiv.org/pdf/1807.05164v3#page=5) concerns counts near the minimum for regular matroids. [Chandrasekaran, Chekuri and Zhu, v1, footnote 4](https://arxiv.org/pdf/2610.33918v1#page=7) discuss a proof issue and a repair for that counting argument. I make no determination about the repair. The distance proof uses neither counting nor regularity. It bounds every minimal support after a controlled enlargement of an arbitrary binary space.

I searched the published programs, local history and semantic index for the selector, products, covariance comparison and minimal supports. I sampled academic references and citing records under preprint and published identifiers where available and checked the linked primary statements. Coverage included S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December and some OpenAlex updates of 26 December. Local history reported staleness. The graph had unresolved identifiers including the ITCS DOI, the December hitting preprint and the coefficientwise comparison preprint, and incomplete references for the regular matroid paper. Priority of this application and the distance lemma remains open.

## What this says about sharing

The [mass obligation](../../../../../../OBLIGATIONS.md) remains open. To contradict this theorem at linear mass using a separator, one would need a conversion to a single exact list on **every** lifted assignment at $`A=O(S)`$, $`r=o(S)`$ and bounded joint range. Agreement with a promised colour permits merging many sources, unrestricted Boolean reuse and arbitrary completions elsewhere. A signed threshold vote can have a varying value on the correct side of its threshold. Neither condition supplies the required normalized identity. Even a conversion preserving all the other costs can lose this obstruction by permitting a diverging joint range. No necessary property of arbitrary Boolean separators follows here.

First recheck the sparse cut argument for a minimal support with a dense cluster at each end and the exterior subtraction when every factor repeats a site and the affine mask hits every window. A distinct next question is whether linear mass forces $`\Omega(S/K)`$ rank for growing $K$ well below $S$, for example $`K=\lceil\log_2 n\rceil`$. The present squared dependence comes from the cost of separating cosets across a cut.
