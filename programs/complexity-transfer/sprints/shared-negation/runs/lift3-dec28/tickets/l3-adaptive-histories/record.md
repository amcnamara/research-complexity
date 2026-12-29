# Adaptive histories on the actual disagreement

**Candidate for [compare](https://github.com/amcnamara/research-complexity/blob/2139d0d6124d90480ecb0406e0071046c1f85062/programs/complexity-transfer/OBLIGATIONS.md).** On the [ordered split host](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), a bound on the number of producer records gives **linear** cost in the number of changes of dependent NOTs. There is also a necessary rank test on the actual circuit without a proof-read hypothesis. The unrestricted comparison remains open.

Keep $P=16v$, $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Use one nonuniform circuit at each order with at most $`P^a`$ physical gates, for any fixed $`a\ge1`$. It must decide both full closures inside the [reviewed disagreement](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) with zero error. In particular every full separator is eligible. The graph, split trees, matching, first-core singleton charge, port order and both closures stay fixed. The circuit pays once for every binary AND or OR and every unary NOT, including all observations, input complements and shared producers. The tests may be chosen after that circuit. Random choices only prove existence of fixed tests.

## What changes

Use $g+1$ central weights with a common setting of the designated flags on both signs. Let $q$ count the remaining varying NOTs needed after the allowed substitutions. Let $H$ bound strict changes of their actual word on the specified positive enlargement chains. Always $`H\le2^q-1`$ for the true maximum. Keep $D=H+1$ in the [stage range](scaling.md#how-many-stages-fit). The [previous result](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/prices.md#cost-of-a-weight-configuration) gave $`g+1=O(R^2 2^H)`$ at joint average ordinary read bound $R$.

Here are two ways to get

```math
 g+1=O((1+\lambda)(H+1)).
```

* **[Reuse physical producers](merge.md#why-one-past-suffices).** Keep one past. Take red from the first proof and blue from the second. Blue must need none of the second history's extra raw ports and the two colors must separate the specified fresh positions. Record the direction and physical name of every distinct crossing supplier, plus the root color. Allow $`P^\lambda`$ records per specified group. An earlier supplier can fill any number of demands, even with crossings in both directions. For the opposite NOT requirements, include high proofs of the inputs to the required zeros and use a larger coherent positive to keep the required ones high. The calculation pays for all predecessor obligations that survive pruning.
* **[Recompute the entire cofactor](rank.md).** Permit different high proofs after mixing. Use the raw menus from opposite ordinary positions, other fresh menus from the union, and the first history alone. Evaluate the clamped main answer **and** the required upstream inputs on the same gates. A rational matrix of rank at most $`P^\lambda`$ with nonzero diagonal and zeros at every failure suffices. The row and column need not share a successful label. Multiplication by the one-sided intersection polynomial gives the count. Each common producer record gives a block of successes, so the matrix hypothesis subsumes the first test.

It suffices to choose one terminal history on each of a $`P^{-b}`$ fraction of bases, for any fixed $`b\ge0`$. This means no small addition on a single untouched copy changes the actual word. The precise cost, quantifiers and existence when the bound is threatened are in [the terminal test](rank.md#terminal-histories). The stronger uniform hypothesis of [the chain argument](merge.md#change-bound) also forces a long chain from almost every covered base under the opposite weight inequality. No claim about an average over independently chosen histories is needed.

**Necessary resource even without short proofs.** Suppose a saving $S$ growing up to $O(L)$ is achieved in the stage range below. At the most frequent weight setting, every such choice of terminal data on the specified fraction forces [some group, even a single center](rank.md#consequences), with minimum fitting rank $`P^{\Omega(2^S)}`$. Thus the corresponding two-party test needs $`\Omega(\ell 2^S)`$ bits even allowing repeated deliveries of each sent wire for free. This counts the information needed for that joint computation across the split. A large matrix rank is compatible with a small physical circuit.

## Quantitative lower implications

Take $u$ physical NOT outputs determined by weight on both required signs in the central range. On their most frequent configuration, $`g+1\ge(8v+1)2^{-u}`$. For total NOT count $`N\ge u+q`$ and the specified low cost $F$ the [price](scaling.md#consequences-for-one-implementation) is

```math
 N\ge\ell-\log_2 F+q-\log_2(H+1)-O(1).
```

Use $`F=1+\lambda`$ for either test above. Further sufficient choices, with all their stated conditions, are as follows.

| Evidence used at the selected histories | Factor $F$ up to constants |
|---|---|
| [Directed physical suppliers](merge.md#a-certificate-that-can-be-combined), at most $B$ names or an alphabet of $B$ possibilities | $1+B$ or $`1+B/\ell`$ respectively |
| [Short ordinary proofs](extraction.md) with the earlier-port allowance and stopped producers | $`R+p+w/\ell`$ |
| [Successful proof graph](width.md) of width $w$, identifying common physical producers, without any read bound | $1+w$, or $`1+w/\ell`$ with a polynomial list of bags |
| [Partial identification](sharing.md) of width $`b_0`$ and the source-vertex allowances | $`R(b_0+1)+p+w/\ell`$, with a further list variant |

The short-proof row requires control of the newly enabled ports left outside the stops. This is additional to the earlier ordinary read condition. The width row allows unbounded reuse of old ports. Its restriction concerns a selected successful graph with all needed zero-input proofs. The estimates do not assert that every cheap circuit offers a graph of this kind.

* The basic stage range covers $`q\le\lfloor\ell/16\rfloor`$ with arbitrary dependence. With the [expanded placement](scaling.md#how-many-stages-fit), the producer and rank results cover $`q\le\lfloor\beta\ell\rfloor`$ for any fixed $`\beta\lt3/4`$ with the previous optional checks, or $`\beta\lt1`$ with only the reviewed regions. The corresponding width ranges are $`\beta\lt3/20`$ and $`\beta\lt1/5`$. A smaller actual $H$ can make larger $q$ eligible. The read and partial identification rows retain their own scale restrictions.
* At bounded $F$ this gives the lower endpoint $`\ell-O(1)`$. At $`F=O(\sqrt\ell)`$ it gives $`\ell-L/2-O(1)`$. Even $`F=O(\ell/L)`$ gives $`\ell-L+\log_2 L-O(1)`$. These apply at every fixed degree on all sufficiently large qualifying orders, including along a subsequence.
* [At the literal cap](scaling.md#the-literal-cap) keep the induced packing, fixed-alphabet Index lifting and rational Tseitin degree premises. The general interval remains $`\ell-L-O(1)\le K_8(P)\le\lceil\ell\rceil-17`$. A raw residual decision of size $`o(P^8/L)`$ and at most $`\lceil\ell\rceil`$ NOTs would still permit the reviewed joint conversion. No new unrestricted gain at this or another degree, including on a subsequence, follows here.

## First failed implication and next test

[One common gate](requests.md) has $`m^d`$ different minimal past supports. On the specified splice at address distance $l$, every high proof needs exactly the union as a minimum, costing $t(d+l)$ old doubles instead of $td$. The fresh cost is $4l$. Opposite requests and repeated resets occur at the same physical input of a NOT in one correct full circuit. The extra branch can be simplified away. Even a fixed common producer and identical active cofactor need not allow the required old leaves to be supplied cheaply.

The [matrix controls](comparison.md) also separate signed rank from compatible labels. One $o(P)$-gate family has a prescribed identity matrix of rank $`P^{\Omega(\ell)}`$. Another has a signed witness of rank $`O(\ell^{3/2})`$ while every all-pairs passing label partition needs superpolynomially many labels. Neither control forces these particular histories or orientations on a dense set of terminal bases for a simplified correct decision.

**Next decision.** Can one choose terminal histories and fresh splits with polynomial fitting rank, or even exponent $`O(\sqrt\ell)`$, using correctness on every residual sign? The adverse case to force is an identity obstruction surviving every such choice and removal of redundant branches on a dense set of bases. A rank bound for arbitrary individual gates is already ruled out. Separately, reaching all $q$ at the worst change count would require an extension beyond the present placement range.

## Comparison and verification

The [reviewed score obstruction](https://github.com/amcnamara/research-complexity/blob/2139d0d6124d90480ecb0406e0071046c1f85062/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-scores/review.md) concerns scores on prefixes of a minimizing sequence. The [dependent switch test](https://github.com/amcnamara/research-complexity/blob/2139d0d6124d90480ecb0406e0071046c1f85062/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-switches/result.md) concerns variation of sufficient reports along switch paths. Here the decisive condition is whether replacing only the fresh menus preserves actual proofs for both polarities on the mixed assignment. No premise comes from Logic3.

* [Jukna, v3, Definition 2](https://arxiv.org/pdf/2207.08701v3#page=8) uses individual degree of a witnessing monomial per prime implicant. [Xiao and Huang, v1, Theorem 3](https://arxiv.org/pdf/2612.38952v1#page=4) bound coverage by read-once accepting walks for another function and model. The present condition permits arbitrary reads given suitable cuts, and tests all needed signs of a single circuit.
* [Amarilli, Monet and Senellart, v4, Theorem 5](https://arxiv.org/pdf/1709.06188v4#page=5) and [Amarilli, Capelli, Monet and Senellart, v2, Corollary 4.3](https://arxiv.org/pdf/1811.02944v2#page=18) compile a bounded-treewidth circuit to equivalent structured deterministic decomposable form. Here only particular successful graphs may have small width. They may change at every donor and no equivalent circuit is compiled.
* The uniform intersection method goes back to [Ray-Chaudhuri and Wilson, Theorem 3](https://www.i-repository.net/contents/osakacu/sugaku/111F0000002-01203-15.pdf#page=6). The [earlier proof](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/Intersection.lean) supplies the even-root factors. See [the matrix comparison](comparison.md#relation-to-prior-methods) for fitting matrices, nondeterministic rank, orthogonality and the modular intersection bound. Priority is open.
* Local semantic and program searches included proof reads, common producers, history rectangles, directed minimum rank and orthogonality. The local history and some vectors reported staleness. Offline citation searches used S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv snapshot 316 through 25 December 2026 and Crossref links of July 2026. Both directions were checked under available preprint and publication identifiers for the main width and matrix comparisons. Reference lists were often empty. The Jukna search used the preprint, the recent Xiao–Huang paper had limited index coverage and the broader academic search was incomplete. The exact preprint statements above were consulted directly. Journal differences and unindexed work remain possible.

From the checkout root, use the pinned Lean toolchain and the sibling Mathlib build.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-adaptive-histories
python3 -B "$d/controls.py"
python3 -B "$d/rank_controls.py"
node graph/github_math.cjs "$d"/*.md
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/Merge.lean")
(cd lean && "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/Fitting.lean")
```

**Formal coverage.** Lean 4.19.0 checked [Merge.lean](Merge.lean) for aligned physical suppliers, the two signs given local proof and domination hypotheses, and leaf inclusion with only the first history. The supplier and leaf lemmas use no axioms. [Fitting.lean](Fitting.lean) checks factorization through the image, the shifted factors and the weighted center bound for any rational matrix with the required diagonal and support. Its three axiom reports and the signed induction list only `propext`, `Classical.choice` and `Quot.sound`. Circuit realization, the residual masks, placement, extraction, combinatorial averaging and scaling remain hand arguments.

**Finite controls.** With Python 3.14.0 [controls.py](controls.py) checked 27 addresses, 378 odd and 351 even ordered pairs, 216 disjoint pairs, 373248 supplier trials and seven switches. Among 1152 aligned pairs of proof colors, 888 used both directions, 576 had repeated demands and 32 used new mixed supports. [rank_controls.py](rank_controls.py) found address rank 27, a signed witness of rank 7 against Boolean rank 35 on the 35-set layer with 630 failed entries, and 12020 checks of the diagonal product. These are finite diagnostics, without independent review of the asymptotic result.
