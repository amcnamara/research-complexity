# Recovering joint directions in a nonuniform remainder

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** A small genuine change can remove **every** fixed-count block while preserving the communication obstruction with a localized negative objective. We can still find the overlapping directions in polynomial work. Rounding supplies candidate arrays. All accepted decompositions use exact equalities.

## How to hide the blocks

Take the [repeated construction](copies.md#genuine-arrays) at `59572f258be4fdfc9a2a6337fa31eb1ea00a1992`, writing $B$ for the normalized clean pairs before the uniform addition. Among the unused labels choose two fixed positions. Take $U$ uniform on all $R$-sets and $V$ uniform on those missing at least one of the two positions. Use the same letters for their normalized pairs. Form

```math
      (1-\epsilon)B+\epsilon(U+V)/2,\qquad
                \epsilon=1/(1+2^{60}R^2).                               \qquad (1)
```

Choose integer fields by multiplying the earlier scale by $`2(\binom{3R}R-\binom{3R-2}{R-2})`$. The fields still have $`O(R)`$ bits and each bit varies with at most one source bit. All masks have positive weight. The [bound (2)](copies.md#statement) still holds with the same splits, parameters and constants. Indeed the only bound required of the addition in [the square calculation](copies.md#why-the-objective-stays-negative-on-every-square) is the upper estimate $`2R^2`$ on each unit square. This holds separately for every mask and hence any probability mixture.

The unique minimum pair is the specified pair. After subtracting **any** nonnegative constant leaving all pairs nonnegative, every mask allowed by $V$ still has positive weight in a realizing law. For every nonempty proper subset, two such masks have different counts there. Append a member or a nonmember of that subset to the same $`R-1`$ labels avoiding both choices and both specified positions. First and second count moments are determined by the pair data, so that subset has positive count variance in every realizing law. Thus no [single independent product with a nonempty primary block](overlap.md#why-a-single-product-cannot-cover-all-mixtures) at `b2c23059446aac620cb812358bb6dc5762b5322d` works, even with arbitrary choice of block, order and deterministic derived events. A whole-set block cannot choose at most two labels. The direct recognition of [the repeated copies](copies.md#a-polynomial-branch-on-the-same-inputs) also fails. After minimum subtraction there is no always-present label and the positive pairs are connected.

There are at least six singleton levels. Away from the specified positions the clean probabilities $`1,1/C,1/(8C),1/(16C),0`$ are distinct and receive the same additive correction. Both special positions are rarer than other unused labels in $V$. Hence five transposition classes cannot suffice. Neither the original array nor the remainder after minimum subtraction meets a single support cutoff $b$ with $`b=o(R^2)`$, since there are positive singletons of order $`O(R^{-2})`$. On odd $R$ no prefix layout of [the matching branch](recover.md) at `c300a73f39a369a827dc96134e544af8a2d295a4` fits, since it requires $`R=2Gm^2`$. At the indicated scale the high layer of [the fixed-mass branch](face.md) at `fc1d272a1131af2265db267d54b2229ab9438cc9` rounds to zero. Thus for these encodings the earlier individual recognition rules can all miss. This statement concerns the specified rules, including the single dense component. It makes no claim about arbitrary combinations of supported components.

## Extracting a clean array with unknown amplitude

Suppose a decoded input can be written $`Y=\alpha B+Z`$ for $`\alpha\gt0`$, with a normalized clean array $B$ having minimum zero, maximum one and entries in $`\{0,1/q,\ldots,1\}`$. Write $`d=\max Z-\min Z`$. No part of this decomposition is given as advice.

**One proposal.** If $`\alpha\gt(2q+1)d`$, put $`l=\min Y`$, $`h=\max Y`$. Round each $`q(Y_{ij}-l)/(h-l)`$ to the nearest integer and divide by $q$. This returns $B$. Indeed both $l$ and $`h-\alpha`$ are between the extremes of $Z$. For $`x=B_{ij}`$, compare $`Z_{ij}`$ to $`(1-x)l+x(h-\alpha)`$. The difference is at most $d$ in absolute value. Since $`h-l\ge\alpha-d\gt2qd`$, the rounding is strict. The circuit uses exact cross multiplication. A zero range can abstain. Ties in a proposal may be resolved in either direction.

**A polynomial list up to the separation of adjacent levels.** Even just $`\alpha\gt qd`$ suffices if more proposals are allowed. For amplitude $`a\gt0`$ and offset $b$, round $`q(Y_{ij}-b)/a`$ clipped to $`[0,q]`$. At $`a=\alpha`$, $`b=(\max Z+\min Z)/2`$ all choices are strict and correct. Enumerate every pattern attainable at strict comparisons. The $`H=q\binom{3R}2`$ boundary lines are

```math
                   b=Y_{ij}-\frac{2s+1}{2q}a,\qquad 0\le s\lt q.
```

Take the positive intersection abscissae of nonparallel lines and zero. Test one positive point in each open interval between successive distinct values, and one above the last. At each such amplitude sort the heights and test the midpoints between successive distinct heights and the two exterior intervals. The order of heights stays fixed within each amplitude interval. Strict inequalities persist on an open neighborhood, so these samples capture the desired pattern even when the original amplitude itself is an intersection abscissa. The number of proposals is $`O(H^3)`$, including all those that need to be rejected. No efficiency claim uses a count of distinct hidden laws.

On the repeated examples every label in a copy depends on at most two local vertex draws, each uniform on 32 states. A pair uses at most four. Therefore $`q=2^{20}C`$ suffices for $B$, including the always-present and unused labels. In (1) the one-proposal hypothesis holds since $`d\le\epsilon`$ and $`\alpha=1-\epsilon`$ in normalized units. It also permits an arbitrarily large common offset fitting the fields. The grid denominator can instead be looped over any paid list.

## Simultaneous exact lift and coverage

Use [the repeated-copy circuit](copies.md#a-polynomial-branch-on-the-same-inputs) to check a proposed normalized array. Require agreement with all regenerated entries. Each successful array is genuine. An arbitrary polynomial circuit returning a success bit and guaranteeing nonnegative loss on every word for each success would suffice here. For each proposal $i$ with integer numerators $`n_{i,e}`$ on the grid and computed success bit $`s_i`$, use a continuous variable $`0\le a_i\le L s_i`$ where $`L=\binom{3R}2 2^w`$ and $w$ is the field width. Require

```math
              Y_e=\sum_i a_i n_{i,e}/q + Z_e
                        \qquad\text{for every pair }e .                 \qquad (2)
```

Use the [four product inequalities](../cc-moment-selective/selection.md#a-linear-lift-with-observable-choices) at `68824fa2d9ff018ec5c13d29ae8bfbf7fbef89f0` per numerator bit to multiply it by $`a_i`$. Enforce nonnegative $Z$ with the homogeneous [support constraints](../cc-rational/support.md#an-explicit-joint-lift) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd` for **all labels** and $`b=4`$, including all cuts through size eight. Allow zero residual mass. All terms have nonnegative mass, hence the cap suffices for normalized proposals. Impose the cube, decoded signs and ordinary Boolean gates as in [the product rule](overlap.md#physical-costs-and-explicit-inequalities).

On each binary input all the proposed bits are forced. Every word has a nonnegative unnormalized loss on the right by linearity, including with fractional choices of the masses. Every actual negative evaluation therefore precludes the whole system. Cancellation encodings of zero pass with all masses zero. No lower bound on a positive loss, or margin around a tie, enters this argument. The other modes and common winner are preserved under the [registered test](../../../../MODEL.md#the-registered-test). Free points can be accepted. The same witness works on all words.

Coverage holds wherever the clean circuit succeeds on the true $B$, the amplitude test holds and the residual satisfies the stated conditions. In (1) the residual is genuine with every singleton at least $`1/4`$. Indeed the special singleton in $V$ has probability $`R/(4R-1)`$, and every other singleton is at least as frequent. Thus one positive proposal mass suffices even though the original fixed-count structure was lost. The lift also allows dense nonnegative remainders satisfying the scaled support inequalities without assuming a hidden law for them.

For a cost bound set $`s=w+\log_2(H+2)`$. Each rational sample, height, cross comparison and rounded output uses $`O(s)`$ bits. Intersection denominators are differences of the slope numerators, and a constant number of arithmetic steps suffices for each subsequent midpoint or comparison from the sampled entries. Sorting and scanning with padded bounds can be done using $`O(H^6s^2)`$ Boolean gates, for example by pairwise ranking with index tie breaks at each sort and scanning every rank. For a proposal checker of gate size $`B_0`$ add $`O(H^3 B_0)`$ gates and $`O(H^3 R^2\log(q+1))`$ inequalities for the products and bounds. Include $`O(N+R^8)`$ more for the cube, entry signs and residual, and a constant number per gate and wire. Coefficients have $`O(s)`$ bits. All tests, including outputting each subset inequality, can be generated in polynomial work in the displayed bounds and the generation cost of the checker. For (1) one proposal already suffices. Neither the checker nor this lift assumes a decision oracle for a moment system.

## Checks and limits

[Range.lean](Range.lean) proves the strict doubled comparisons for the single proposal, after subtracting the minimum noise. The [pinned invocation](probe.md#verification) with `Range.lean` reports only `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B range.py` here. [The replay](range.py) checks 84,800 interval endpoints, 48 separated level patterns and all 522,753 pairs of a smaller randomly relabeled example with cancellation fields, a nonuniform perturbation, six distinct singleton values and two recovered blocks. It uses [the earlier product check](overlap.py) and checks the numerator equality against the known decomposition. For levels `(0, 1, 4)` and observed entries `(0, 9, 20)` the list recovers the levels even though rounding from the extrema gives middle level two. It does not certify the asymptotic estimates or the general arrangement argument.

The line enumeration is elementary. The continuous weights and support reasoning adapt the cited constructions. The joint comparison uses the positive form argument of [the repeated examples](copies.md). All statements here are author deductions. Priority is open. When two or more unknown components have comparable variations, the range guarantee can fail and polynomial coverage of the full grid is still open.
