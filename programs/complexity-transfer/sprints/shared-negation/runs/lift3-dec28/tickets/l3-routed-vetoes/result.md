# A sharp bound on selected veto levels under adaptive routing tests

**GUARD · reuse · candidate.** On one pair of residual laws, the optimal positive hit mass per selected veto level is

```math
              \Theta\!\left(\frac{\min(\Delta,\ell)}{P}\right)
```

when the bank can recognize hits that survive $\Delta$ more permission additions by the adaptive tests below. This holds at **any** levels, including the highest possible one. A bank allowed to follow the whole state path without that condition obtains $`\Theta(\ell/P)`$ on these same laws. Separately, a constructive guard follows changing paths on the actual host with a charge proportional to their surviving branch incidences. The concentration needed to use it uniformly is open.

## Comparison and quantifiers

Use [the original brief](../../../../SPRINT.md#remaining-work-in-lift3-dec28), the [fixed experiment](installation.md#fixed-setting) at `c060812c806717c8acbca153a2de1d39121b3dfc` and the [reviewed projections](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c`. Keep the labelled ordered split graph, trees, matching, requests and singleton charge at the first core vertex. Let $`P=16v`$, $`\ell=\log_2P`$, $`L=\log_2\ell`$. A full decision must accept every superset of a coherent binary edge row in $U$ and reject every subset of a common two-entry table column in $V$. The gap is free. Use deterministic nonuniform circuits on the raw ports. Count physical binary AND, OR and unary NOT gates once, including polarity changes. Inputs, wires, fan-out, depth and constants are free. Compare at $`P^8`$ literally.

Let $`Z=\{F_-=0,F_+=1\}`$, $`X=U\cap Z`$, $`Y=V\cap Z`$. For laws $\mu$ on $X$ and $\nu$ on $Y$, choose whole-cube positive pairs $`B_i\le A_i`$ after seeing both laws. Write $`G=\sum B_i`$. Let $\alpha$ be the positive probability of at least one hit $`A_i-B_i=1`$ with $G$ in a prescribed set of $b$ levels. Bound the sum $\eta$ of all individual negative hit probabilities before any masking by $`\alpha/4`$. By [summing the margins over the levels](persistence.md#statement), some common threshold gives relative margin at least $`\alpha/(2b)`$. Its gates must also be paid for. The chosen level can depend on both laws.

Retain the three [lower inputs](../l3-independent-bins/result.md#comparison), including simultaneous induced packing at all specified integer scales, full fixed-alphabet Index lifting at $`q=2^{32784}`$ and the connected odd Tseitin rational degree exclusion. Fix any exponent $`a\ge8`$ for the lower tests. We choose the law constants once at that exponent, independent of the saving or stride. Each conclusion concerns all sufficiently large orders, with the same exponent along any indicated subsequence. All gate constructions below fit below their stated prices without using hardness of the underlying sign as an unpriced gate.

## What survives routing and adaptation

The [previous handback](../l3-independent-bins/result.md) at `c80a2355b02ae48f859d9c97c5b211158f274afb` allowed a third minimal permitted cell or a high threshold to escape a restriction on individual vetoes. This time the charge is on **the final count at actual hits**. It is unaffected by the number of minimal cells. It concerns neither a pointwise fraction of hitting candidates nor information passed at an assumed circuit cut.

1. [Install the hidden switches](installation.md) in a necessary system of the same residual. Whole groups of payloads change route at fixed counts. An odd marginal witness must keep all three entries of a cancelling marker. A random prefix of $`n=\Theta(P)`$ usable permission packets supplies increasing words on both signs. Two independent decreasing sweeps still have $`\Theta_a(P/\ell)`$ steps each.
2. [Test only persistence](probes.md). At fixed $`0\lt\sigma\lt\beta\lt1`$ the law uses $`m=\Theta(P^{1-\beta})`$ groups. An adaptive query can reweight polynomially many terms, each inspecting up to half the factor columns and $`P^\sigma`$ further switches adaptively. It can read an abelian sum at the logarithm of the group size or make a real threshold comparison at logarithmic charge, with the stated range condition for whole-column terms. There is also a [formula option](probes.md#extension-to-formulas-selected-after-earlier-answers). The budget is a sufficiently small constant times $m$. This restricts the description of an event after the exterior is fixed. It supplies no information to the physical circuit.
3. [Bound and attain the ratio](persistence.md). Require such a description only of the hit at both packet prefixes $`p,p+\Delta`$. It suffices for the union of these events. A hit that disappears forces a strict increase of $G$, or is terminal. Each chosen level pays at most $\Delta$ times per packet line. Persistent hits cost at most $`2\eta`$ up to tiny error. The two decreasing sweeps supply the separate $`O(\ell/P)`$ bound without any response hypothesis. Matching banks have zero individual errors on $V$ and cost $`O_a(P^4\ell^2)\lt P^6`$ including selection. One covers all positive draws. Others use only the last eligible count with AND, or only zero with three permitted minima and OR. The same law works for every stride.

For a single exact decision let $T$ be its actual NOT-input word in topological order. [The word implication](persistence.md#a-single-physical-decision) gives

```math
            k\ge\ell-\log_2\min(\Delta,\ell)-O(1)
```

if acceptance with unchanged word across that stride has the response property. This follows by applying the bound to the ordered word comparisons, priced separately at the original degree. In particular bounded stride reaches the lower endpoint and $`O(\sqrt\ell)`$ reaches the midpoint. More generally $`\Delta=o(\ell)`$ gives a diverging improvement of $`\log_2(\ell/\Delta)-O(1)`$ over the inherited lower comparison **within this class**. Conversely if $`2^k=O(P/g)`$ with $`g\to\infty`$, the unchanged-word event on $\mu$ has probability at least $`1-O(\Delta/g)`$ by monotonicity on a packet line. It vanishes on the opposite route sign. For $`\Delta=o(g)`$ any correct adaptive description therefore exceeds the budget on $`1-o(1)`$ positive mass by truncation in (4). This is a necessary response property of a hypothetical saving, even if it occurs only on a subsequence.

## A guard for actual alternative paths

[Select sparse veto levels jointly](branches.md#select-only-the-levels-that-matter) with both reviewed projections. Any exact correction on the residual with $`b=O(P)`$ useful levels and a bank of joint positive price $`P^6`$ as there gives a full decision at $`P^8`$ with $`\log_2(P/\ell+b)+O(1)`$ NOTs. Crossing a selected interval can suffice even when its starting veto count is unlisted.

[Recover paths](branches.md#a-score-on-the-unmodified-binary-host) by marking unit errors that can be repaired in the binary affine equations, then [contract dense blocks and remove regions with changing attachments](regions.md). After a fixed grouping of at most $`\lfloor\ell/512\rfloor`$ physical vertices per block, only the remaining branching of ambiguous edges enters the score. Each exact-score pair costs $`O(P^{13/4})`$ for all possible paths. Up to $`P^2`$ alternatives, with the indicated positive filters and all thresholds, fit below $`P^6`$ eventually. No routing input or matching advice is required.

With the identity filter, [either law can suffice](regions.md#two-separate-sides-of-the-decision). Positive mass $\gamma$ on $t$ scores gives margin $`\gamma/t`$ against every negative law. Negative mass at least $`3/4`$ on $t$ scores gives margin at least $`1/(4t+2)`$ against every positive law by adding one pair per intervening gap. If available for every pair of laws with constant $\gamma$ and $`t=O(P/g)`$, $`1\le g\le\ell`$, these lists would give $`\ell-\log_2 g+O(1)`$ NOTs for both full closures even at degree seven. At degree eight there is also room for the larger filtered bank with $`b/\alpha=O(P/g)`$.

For the exact one-sided restrictions, if the excess above degree two in each surviving component is at most $K$ on either required residual side, one decision is correct there and on the entire opposite closure, also outside the disagreement. Its cost is $`O(P^{17/4})`$ and $`k\le\ell-L+\log_2 K+O(1)`$ for $`1\le K\le\ell`$. Bounded $K$ reaches the upper endpoint, $`K=O(\sqrt\ell)`$ reaches the midpoint and $`K=o(\ell)`$ gives an unbounded saving on the stated restriction.

## First failures and next decision

The raw state path already evaluates the hidden sign in linear positive size on the installation. Its persistent event fails the adaptive hypothesis. On the constructive side, [the split link trees allow linearly many occupied scores](regions.md#a-linear-score-range-after-all-the-deletions) on $X$ even with every peeling round, for the singleton grouping. The same example has a common row, so another test wins. Neither argument proves an unrestricted improvement at degree eight, at another fixed degree, or on a subsequence. The general comparison remains open.

The next decision is whether a law admitting neither sparse scores nor a cheap common row can force many genuinely indispensable branch incidences **after** all permitted choices of grouping or filtering. For a proposed lower transfer the opposing test is the granted raw state propagation. Any new restriction must explain why a saving would limit that propagation on persistent hits. See [verification, sources and remaining proof boundaries](checks.md). No independent review or priority claim is made.
