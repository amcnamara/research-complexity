# Actual matches forced by a cheap guard

**GUARD · reuse · candidate.** For the [balanced width-four separator](selector.md), every sufficiently large eligible product has a linear fraction of expensive $j$-bit positive labels, even if one chooses the product after seeing the circuit. This holds whenever the number of labels exceeds a fixed constant and each label has room for at least $`\log_2 P`$ full words. Many of the expensive pairs are close in label index and have disjoint intervals of possible cuts. The proof uses a second comparison on the same physical wires. It does not assume that arbitrary strictly descending positive sequences have large spacing.

## A general descent on matched inputs

Use the signs, costs and product of [the band argument](bands.md#products-and-budget). Each block has positive top. Its monotone separation cost exceeds $M$. The chosen positive wire and constant substitution must be fixed throughout. Write $p$ for the original **full** $k$-bit NOT-input word as an integer. Take $`j\le k`$ and partition the $`2^j`$ early labels into $r$ consecutive nonempty intervals. Use one fixed early guard per interval on the product. Require these properties of the first $j$ monotone replacements.

* Inside the interval the first collision (if any) forces the correct sign by [sweep (4)](guard.md#the-physical-guard-and-an-interval-price). A match means that at **every** position the producer and replacement are complementary.
* Negatives below the interval and positives above it have a collision forcing their sign. There is no condition on the other two exterior cases.

The interval tree gives this behavior, as do [staged strategies](staged.md) under the stated exterior requirements. Different intervals can use different strategies. No new strategy is chosen upon seeing a new exterior.

At each active slice freeze earlier positive choices and later tops. Let $t$ be the transcript at the current top. Suppose there is a positive circuit $H$ costing at most $A_0$ that rejects all negatives on the slice and accepts each positive with $`t-p\lt h`$, for a fixed positive integer $h$. This circuit may depend on the slice. For a guard whose positive auxiliary gates cost $L$ it suffices that

```math
 s+L+4j+A_0+1\le M. \qquad (14)
```

For the interval tree with joint test cost $T$, replace $`L+4j`$ by $`T+E+j`$ using (5), with $`E=0`$ for a single label. These are per-interval bounds, with a **single copy** of the source.

At each step consider the interval $I$ of the current top. All words in the slice are at most $t$, by monotonicity of the original transcript. Let $b$ be the maximum original negative word. Then the following alternatives suffice for a save.

1. A positive below $I$ has $`p\lt b`$ and $`p+h\le t`$. Save it and leave the interval.
2. There is a **matched** positive in $I$ with $`p+h\le t`$ and a **matched** negative in $I$ with strictly higher original word. Save this positive.

**Proof.** OR the ordinary fixed comparison at $b$ with $H$. This costs at most $`s+A_0+1`$. It rejects all negatives. By block hardness some positive fails it, hence has $`p\lt b`$ and $`p+h\le t`$. If the first alternative is unavailable then $b$ is in $I$. Moreover all positives with $`p+h\le t`$ are in $I$, since any one below $I$ would be below $b$.

Take $c$ to be the maximum word of a matched negative in $I$, or zero if none. Use this monotone circuit on the active block.

1. Wire the early replacements of $I$ in place of the first $j$ NOTs. Freeze all remaining NOT outputs to the complements of the corresponding suffix bits of $c$. Compute the resulting producer wires $`g_1,\ldots,g_k`$ and the modified output once.
2. Start at that output and sweep **all** positions backwards. At $i$ use AND with $`g_i`$ for $`c_i=1`$ and OR with $`g_i`$ for $`c_i=0`$.
3. Use this answer as tail for (4) on the first $j$ positions, using the same wires as in step one. OR the answer with $H$ **after** the outer sweep.

On a match the first $j$ readings are genuine even if the actual early label differs from the prefix of $c$. Up through the first difference from $c$ in the suffix, all readings are again genuine. Thus the inner comparison accepts matched positives with $`p\ge c`$ and rejects matched negatives with $`p\le c`$, including ties by the source output. On any first collision the outer sweep ignores the inner answer. This handles earlier exits of negatives, including those below $I$. The hit at the end handles positives below $I$ as well.

The source contributes $`s-k`$ binary gates and the inner comparison $k$. The outer sweep uses at most $4j$ more, giving (14). Relative to (5) only the extra $j$ early fixed comparisons and the final hit and OR are needed. Every negative is rejected. If there is no second alternative, then every positive missed by $H$ either collides correctly in $I$ or matches with $`p\ge c`$. This contradicts block hardness. In particular a matched negative must actually exist when the second save is needed.

### Counting the visits

Successive images of the saved words are coordinatewise nonincreasing. Within the same interval all **matched** saves have the same original $j$-bit prefix. Indeed both rails at every early position are monotone functions in the fixed modified computation. Complementary pairs comparable in both coordinates must coincide. This comparison works across different active slices because the guard was fixed on the product. Only the hit and inner comparison change.

Set $`B=2^{k-j}`$. On entry to an interval allow one arbitrary word. Every subsequent save staying there matches and decreases the word by at least $h$. Those matched saves all lie in one bin of span $`B-1`$. An interval once left cannot recur. Including the original top gives

```math
 m+1\le r\left(2+\left\lfloor\frac{B-1}{h}\right\rfloor\right). \qquad (15)
```

For example, a potential from the bottom interval upwards credits each whole lower interval the parenthesized amount. The current interval earns that amount on entry, then $`1+\lfloor v'/h\rfloor`$ on a matched save with suffix $v'$. This positive integer strictly decreases. The proof forces an actual sequence with interleaving negative witnesses. Equation (9) instead counts a modified suffix. One can use whichever bound is stronger at the available costs.

## An obstruction on every large product of the selector

Use the fixed physical circuit in [the selector test](selector.md#fix-the-circuit-first) with the original ordered split graph, singleton charge, both closures, zero error and $`s=O(P^6)\le P^8`$. The [PREFIX minimum argument](../l3-prefix/prefix.md#why-every-fresh-minimum-is-far-away) at `86776e03576e6c0ac760925189493f018671a5f0` gives the required hit. We give the details because its use here is different. It must cover the nearby positives even when far positives exist. The [alternate walk](../l3-prefix/switch.md) at the same pin explains why spacing for arbitrary strict saves would be unjustified.

Let $`\ell=\log_2 P`$, $`d=\lfloor\ell/2\rfloor`$ and $`h=\lfloor(d+1)/4\rfloor`$. For the image $z$ of a slice top, let $`\mathcal S(z)`$ be the nonempty affine space of common crossing assignments satisfying every group hull. For any positive image $`x\le z`$ with score loss at most $d$, the nonempty smaller space $`\mathcal S(x)`$ is obtained by at most $d$ additional affine equations, one per unit of lost local dimension. Pullback to crossing assignments cannot increase that count. Its relative size is at least $`2^{-d}`$. Only $d$ groups can have changed hulls, with at most $CP$ choices per change for a constant $C$, since the groups have bounded size. Padding the list of changes gives at most $`(1+CP)^d`$ different spaces.

Sample $`2^d(1+\lceil d\log_2(1+CP)\rceil)`$ independent uniform points of $`\mathcal S(z)`$. The chance of missing any of those spaces is less than one by the union bound. Hardwire a successful list and OR its membership tests. A fixed point is tested by computing the local lists, ORing over subsets witnessing hull membership at each group and ANDing across groups. This costs $`O(P)`$ monotone gates per point and rejects every negative by parity. The total $`A_0=O(P^{3/2}\ell^2)`$ pays for all gates. No runtime randomness is used. A score loss at least $`d+1`$ causes a bin loss at least $h$ and a word loss at least as large, also for the balanced encoding with holes. Thus the constructed hit meets (14)'s coverage requirement.

Fix any constant $`0\lt \eta\le1`$. On **any** eligible product with $`m\ge\eta P/\ell`$ and $`B\ge\ell`$, since $`2^k\le2P`$ and eventually $`h\ge\ell/16`$, (15) forces

```math
 r\ge\frac{m+1}{2+\lfloor(B-1)/h\rfloor}
    \ge \theta 2^j,\qquad \theta=\eta/36. \qquad (16)
```

No packing, lift or degree theorem is needed for this implication given the product hardness. The [concrete product](selector.md#one-product-many-blocks-at-each-split) supplies instances under those premises. The conclusion covers all products even chosen after the selector. It also applies with padding on the right in the PREFIX implementation.

## Many individually expensive, nearby pairs

Fix an integer $`w\ge4/\theta`$ independent of $P$, and take $`2^j\ge4/\theta`$ in the preceding range. Consider separating all product positives at $j$-bit label $a$ from all required negatives at label $b$, where $`0\lt b-a\lt w`$. Use the same wire map throughout, allowing a different monotone circuit for each pair. Call the pair expensive if this costs more than $U$. The following choices both work.

| Single-block separation cost exceeds | Pair threshold $U$ |
|---|---|
| $`P^8`$ | $`P^8/w^2`$ |
| $`4P^{10}`$ | $`P^8`$ |

**Claim.** There are at least $`\theta 2^j/2`$ expensive pairs with pairwise disjoint sets of boundary positions $`(a,b]`$.

For each expensive pair regard its integer boundaries as an interval. Choose a remaining interval with least right endpoint, cut at that endpoint and discard all intervals containing the cut. The next interval starts strictly beyond the preceding cut in boundary positions, so the chosen intervals are disjoint. Say there were $e$ choices. Cut also after every $w$ labels. This gives at most $`1+e+\lfloor(2^j-1)/w\rfloor`$ ranges, each with at most $w$ labels and **no** expensive pair inside.

In such a range of $n'$ labels use every ordered low-positive, high-negative test once at its first difference, as in [equation (8)](bands.md#products-and-budget). AND over right labels, OR over left labels. Even with no sharing the joint cost is at most

```math
 T\le\binom{n'}{2}(U+1)-(n'-1).
```

This is at most $`P^8/2+O_w(1)`$ in the first row. In the second it is $`O_w(P^8)`$. In either case $`s+T+E+j+A_0+1\le M`$ eventually, using $`E\le3(w-1)+8k`$. Apply (16). Subtracting the two extra terms in the range count gives the claim.

Each chosen pair requires its own distinct low positive label and high negative label. At its first difference the boundary of the corresponding split lies in $`(a,b]`$, so these splits too are distinct. Every one of their tests (1), and each corresponding positive-label test in (6), must exceed $U$. This gives a limit even on small lists of exceptional **outcomes**, in addition to the joint interval price. Disjoint boundary positions imply no additivity of circuit sizes.

This obstruction uses slack above the actual circuit size. Merely requiring single-block cost above $s$ need not pay for (14). No bound here rules out guards on a hypothetical separator with a growing saving, bounds the best common load $J$ over products or improves the unconditional NOT lower comparison. A useful further test would restrict to growing savings and seek a bound on the number of disjoint costly pairs at a budget allowing all remaining interval tests on one product.

## Checks

[Matches.lean](Matches.lean) verifies the two-cut extraction from its behavioral and hardness hypotheses, equality of comparable complementary rails and the decreasing potential bound with $`\mathrm{bound}=B-1`$. At Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `exitOrMatch` uses `propext`, `Classical.choice` and `Quot.sound`, `rails` none and `capacity` just `propext` and `Quot.sound`. Circuit interpretation, construction of the hit and application to products and pairs are hand deductions.

[matches.py](matches.py) uses the [physical multiplexer control](replay.py) through four bits. With the hit supplied as one input, all 3,440 merged circuits have no NOTs and the predicted additional $`j+1`$ gates. The 174,524 required outputs include 61,000 lower negative cases. In 24,991 cases the outer sweep corrects a wrong inner answer. There are 88,900 matched evaluations with early bits different from the inner cut. This is finite coverage of the wiring only.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-guard
python3 -B "$d/matches.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Matches.lean")
node graph/github_math.cjs "$d/matches.md"
```
