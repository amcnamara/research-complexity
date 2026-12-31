# How far can one shared correction reach?

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author candidate · Open**
[Brief](../../../../SPRINT.md) · [Previous result](../ir-internal/result.md) at `89754e41e1547341321780aa8361183a4a5e91d9` · starting main `8c2eeec8e8e645e05f66c0cc62231412dd333619`

## Decision

Many comparisons can each admit one cheap correction and still resist **every** common correction. On the supplied graphs below, at every largest admissible partial graph, $`\Omega(m^2)`$ surviving comparisons remain individually repairable with one helper each. Yet one new dimension outside the desired space recovers at most **one** new desired dimension. Both statements include the first missing comparison. This defeats the inference from individual to simultaneous repair, even when each inactive input can be changed independently.

The unrestricted rate for $G$ stays **Open** beyond the [reviewed lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) of $`\Omega(D_n\log D_n)`$ at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. For the independent two-lift target $V$ the verdict is **Open** too. The argument uses the order of real positive parts. It gives no common deletion of rows in arbitrary lifts with unbounded fibers. There is no class conclusion.

## Operation and price

Use the homogeneous limit in the brief for all real prices on singles and pairs, including bounded uniform absolute error before taking the limit. Allow unrestricted signed affine maps, skips, depth, reuse and redesign. Count each physical binary maximum once. Take $`M=G(m)`$, $`k=\lceil2\log_2(m+1)\rceil`$ and $`n=m-k`$. Choose one spanning list of weighted register faces and one sublist. Use the true directional graphs and base, with the compensating base weight. Every evaluation must give the complete $`h_n`$ at every child price. Only this one combined construction enters the cost.

[Shared input (2)–(7)](glue.md) at `ed3c7a99e6ca4a63b599ac10ce3795038d95a6b5` lets one new positive part use different inputs on different price regions. For a receiver take a paid nonnegative reading vanishing wherever the receiver is positive. It suffices to match its desired output on the zero set of that reading. Subtracting a fixed multiple suppresses any other positives. Individual helpers can be combined if one available linear combination agrees with each helper input up to nonzero scale on the respective zero sets. Test all equations jointly. Different outgoing signs of the **same** helper never conflict. In particular the local example achieves the exact cost $`s+1`$ for $s$ outputs in place of $`2s`$ for their inputs and outputs, after the stated common preparation.

Use [internal (3)](../ir-internal/internal.md#2-sum-the-errors-before-requesting-any-signals) to recompute all signed demands, including the scalar, after any change. Let $`b_0`$ pay for common preprocessing, $T$ be the dimension of the proposed readings and scalar over those inputs and $B$ be the allowance for outside readings. At a generated space write $i$ for desired and $e$ for outside dimensions. For [progress (6)–(8)](../ir-internal/progress.md) the test is

```math
 b_0+T+B\le C,\qquad Te\le Bi,\qquad
 C=\lfloor M f(n)/f(m)\rfloor
```

or $`C=\lfloor(1-\delta)M\rfloor`$ for fractional deletion. A block adding $`\lceil T/B\rceil`$ independent desired readings with one outside dimension preserves this inequality when $`B\ge1`$. It pays for the helper once and for every independent hinge it builds. Other options are to generate an additional in-space hinge, use a bigger block satisfying $`T\Delta e\le B\Delta i`$ or finish the scalar in budget. Strict dimension progress at each incomplete state suffices by iteration.

## Worst case and exits

1. [Actual averages](patch.md) at `1201f160e5e27d7837763fbfaa7dad6289f2a711` start from any minimum. Either a compressed direct child already fits or the construction supplies a test with unshifted surviving comparisons, omitting unused signals. Two probes from a spanning list give different inactive inputs. Their uncorrected combination even uses the wrong positive inputs. A tree on independent pair scores and a trimmed original graph preserve the full target. The starting excess is $`6(D_m-D_n)+4D_m+3r+3j+4=O(m^2)=o(M)`$ for $r$ tree nodes including $j$ bottom nodes. The displayed repaired replay still exceeds $M$. Simplifying the parent first removes the counted hits of the tree construction.
2. [Every largest admissible graph](maximum.md#3-every-maximum-under-the-prior-budget) faces two independent equality planes where both outputs are positive. No change on either inactive region can reconcile those planes. More generally the slope count gives $`\Delta e\ge\Delta i`$ for **all** extensions, even through other combinations or completely new circuits. The space of proposed hinges alone needs outside readings before it can be generated.
3. [Changing the desired space](maximum.md#4-what-changing-the-target-space-can-buy) by $c$ new dimensions permits at most $`1+2c`$ desired dimensions with at most one new outside direction. Swapping omitted hinges for inner helper proposals attains this when enough fresh triples remain. Near cubic this gives the fewest new proposal dimensions needed to reach the local threshold. It buys no scalar guarantee. Any full redesign within $C$ must discard at least $`r-B`$ independent dimensions of the old prefix, even with free slot reuse. Discarding the entire construction remains legal.
4. [No parent excess](maximum.md#6-a-control-with-no-change-to-the-minimum-parent) is necessary to get an adverse **shifted** proposal space at putative near-cubic records. This test pays for child preprocessing and uses the original probes. It says nothing adverse about the best proposal choice or the unshifted readings of that same minimum.

## Reopening test

On an actual minimum try the **unshifted** first unavailable hinge, with a choice of probes and a generated prefix that can still finish. Exhibit enough independent receivers satisfying [the joint equations or the packing test](glue.md#3-combining-different-helper-inputs-by-linear-equations) along one path. At a failure, try changing the prefix itself before choosing replacements. Show how the replacement readings are generated and the final scalar becomes available, with every abandoned or newly charged comparison accounted for against $M$. The missing implication is existence of this favorable path or another affordable scalar at each putative record.

With no initial excess or extra preparation, $Q$ uniquely hit positions give $`T\le M-Q+1`$. Use $`B=\lfloor Q/2\rfloor`$ when $`M(1-f(n)/f(m))\le Q/2-1`$. The threshold is then $`O(1+M/Q)`$.

| Desired rate | Sufficient coverage with that path |
|---|---|
| $`m^3/\log_2^2(2m)`$ | [Known coverage](../ir-minority/mixture.md#3-finding-a-large-deletion-budget-in-the-adverse-family) of $`Q=\Omega(m^2/\log m)`$ gives threshold $`o(m/\log m)`$ at record lows tending to zero. |
| Cubic | $`Q=\Omega(m^2)`$ would give $`o(m)`$ at those records. |
| Each fixed $`A\ge4`$ without bound | $`Q=\Omega(M/\log m)`$ would give $`O(\log m)`$ and $`AkM/m=o(Q)`$. |
| Fixed fraction | $`Q=\Omega(M)`$ at every large minimum would give a constant threshold and deletion of at least $`Q/4`$ on one child. Iteration to half size would yield $`2^{\Omega(m/\log m)}`$. |

The stronger coverage conditions and the favorable path remain unproved. No losses on alternative children add.

## Attribution and checks

[Golovnev, Hirsch, Knop and Kulikov, MFCS 2016, Definition 4 and Theorem 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.46/LIPIcs.MFCS.2016.46.pdf#page=8) and [ECCC TR16-119, Theorem 2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=8) use disjoint stable Boolean blocks. Fixing outside a small set can expose a selected bit up to negation. Replacements may depend on all remaining variables. Here the bits label maximizing words, while the actual inputs include arbitrary real pair prices. Disjoint block recovery is missing. Only the need to charge simultaneous substitutions carries over.

[Earlier rewiring](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/rewiring.md) at `b19db12fbf4c1dcf81ca9c8b118d1376efebbd74` prescribed comparison functions. Here all gaps may change. [The guard proof](glue.md#attribution-and-checks) compares inactive edges and piecewise linear error bounds with the new joint realization requirement. Searches on 31 December 2026 included program history, public semantic matches and sampled offline references and citations for `2306.06179`, `2107.09370`, `2112.12982`, `2210.02606` and available editions including `10.1007/s00365-022-09578-1` and `10.1007/s10994-023-06355-4`. The offline snapshots were S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 through 29 December and July 2026 Crossref links. Local history indexing was stale. Edition coverage is incomplete, including missing citation links for Dolgopolik (`10.1007/s11228-023-00694-z`). Priority is open.

Three Lean files check the stated component lemmas. Three exact Python checks exercise the operation, graph and dimension counts. The linked notes give commands, reported axioms and the hand-proof boundaries. The extension to shifted proposals is by hand. These are author checks pending independent review.
