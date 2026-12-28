# No inverse-polynomial gap for the ordered vote square

BALANCE · [realization](../../../../../../OBLIGATIONS.md) · owner refutation of the proposed gap · [checks and prior work](evidence.md)

**The gap fails for every fixed level multiplier.** Use the [one-isolate laws](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data), with the [fixed universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) and the [original compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). Let $B$ be the formal vote total and $L$ expectation evaluated term by term on the applicable joint laws. Put

```math
 s=S(j)=2j+4+(j+2)^d,\qquad n=2cs^2,\qquad k=\min(n,C(j+1)).
```

There is one fixed infinite sequence of **rejected** guesses $`j=J2^a-1`$. For every fixed integer $`C\ge1`$ there is an effective $`\gamma_C\gt0`$ such that for all sufficiently large $a$ the following is possible at that size.

* Keep name one the sole isolate. Supply nonnegative normalized rational laws for each set of up to $k$ names. Include complete named induced balls of the original radius, simultaneous graph extendibility on each positive answer, and the [joint preorder tests](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) on all queried checked roots. Impose every restriction equality, also for comparisons. There is no inventory, class of predetermined nonisolated winners or separate vote mean.
* The scalar satisfies

```math
 0\lt Q=4L[(B-n/2)^2]\le 2^{-\gamma_C(\log_2 n)^2}.
```

This includes arbitrarily large fixed effective choices of $C$ in [the exact result](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#level). Thus a test allowing additive error $`n^{-A}`$ at zero accepts false positives for every fixed $A$. The issue persists even with exact arithmetic in all other equations. In fractional binary digits a universal tolerance would need at least order $`(\log n)^2`$ on these examples. This leaves open whether a polynomial **number of bits in** $n$ suffices. The construction gives an upper bound on the smallest attainable positive score on the rejected family. It gives no general lower bound of this scale.

## Proof

1. [A fixed three-tape table](grid.md#the-actual-table) writes streams of odd total parity and could halt only by reading every bit with even total parity. The outer guess carries this description, the empty word and a unary suffix. No branch accepts. The [clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#exact-outer-times) is injective in the guess, and compiler soundness rules out any other balanced graph at this same order. On every full graph $`(2B-n)^2\ge4`$ by integrality. The same lower bound holds for any genuine probability on graphs.
2. [Prescribe sparse writes and reads](grid.md#an-impossible-prescribed-stream) indexed by a slowly growing grid. Consistent laws on small edge sets obey every parity test they see. [Extend them with signs](grid.md#a-signed-extension-with-controlled-weights) to the full bit strings, controlling the total cost of signs by $G$. Each assignment specifies one actual graph, allowing wrong computation letters. [The physical scan analysis](scans.md#from-a-bit-string-to-one-square) gives the correct ballots at each fixed pair of slots in these signed marginals. Its signed score is zero. The signed tables alone need not be nonnegative on large observations.
3. Uniformly name all slots other than the isolate. At a fixed placement, intersecting coordinate patches group nearby observations. [The window bound](scans.md#a-window-of-columns-and-ticks) counts even the joint tags carrying idle physical reads. The spacing of payloads ensures that **any** placement with fewer than $`p=\Theta_C(\log n)`$ groups meeting the variable rows uses only the small positive marginals. This is where padding the inner stream and erasing it before the hold matter.
4. For the remaining placements use [one common correction experiment](copies.md#a-probability-family-for-the-correction). Delete a random strip from the main square and spend the freed vertices on $`T=\lfloor\sqrt j\rfloor`$ copies of the variable rows with margins, plus a path. This graph keeps the size and sole isolate. There is enough space by [the duration bound](scans.md#duration-of-the-variable-part). The row order can tie different copies, preserving all tested comparisons. When deletion misses the observation, each of $p$ groups can move independently to a copy without changing the answer. Counting **injections of all mentioned names** gives a factor at least $`T^p/2`$ in probability after averaging the deletion.
5. [The counting inequality](copies.md#combining-the-laws) makes every entry nonnegative after adding this correction with coefficient $`\eta=2G/(T^p+2G)`$ and scaling the signed part by $`1-\eta`$. Normalization and restriction hold exactly. Every positive tuple comes from actual jointly observed balls. Its ballots are always tested on those balls. The final scalar is exactly $`\eta Q(\nu)`$ for the correction distribution $`\nu`$, with $`4\le Q(\nu)\le n^2`$. [The parameter estimates](scans.md#applying-the-two-bounds) give the displayed inequality.

In particular the laws cannot be marginals of a single positive distribution of graphs once the upper bound is below four. Rejection here uses only the physical clock and compiler. To conclude that **exact** scalar feasibility is impossible for these laws at the parent level, invoke the separate [exact implication](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#implications).

## Where conditioning loses the estimate

The [scalar inequality](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md) gives $`0\le L[(n-2B)(n+1-2B)]\le3Q`$ at this level. In [the exact proof](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md) the split expression expands with $`D=A+U+2F`$, counting corners, uncovered nonisolates and twice the eligible failures. Exact zero excludes nonnegative defect terms on **support**. After retaining a corner, the tied first-column mass is one at a retained root, giving the second moment $`L_E(W_X^2)=s^2`$ and the weighting by $`s+W_X`$. Small positive defect mass does not give these exclusions.

Here is an explicit conditioning in the constructed tables. For large $a$, retain three distinct nonisolated names. Require the first to be a checked corner and the others to be two distinct tied checked first-column roots outside the first row. This event is read from the joint balls and comparisons.

* In all original squares there is only one first-column root in each row. The event and **all its extensions** have zero contribution from the signed experiment.
* In the correction choose a deletion away from the corner neighbourhood, possible since $`l=o(s)`$. Take the two roots in distinct band copies on the same interior nonzero row, far from both cuts. They are checked geometrically. Uniform naming gives the event positive mass. Fix any full positive answer $E$ inside it.

Thus $`0\lt\Pr(E)\le\eta`$. The conditional laws equal the restrictions of the ordinary correction distribution conditioned on $E$, so $`4L_E[(B-n/2)^2]\ge4`$ with two further names available. The tied first-column mass at the second root is already at least two. This demonstrates loss of the conditional conclusion even with a corner retained. The argument uses linear contributions to every extension of $E$, without interpreting signed weights as posterior probabilities. More generally the many separate copy choices in the proof are precisely what permit a very small unconditional coefficient to dominate negative contributions on large dispersed observations.

## Arithmetic controls at the identical compiler

Use the empty word in all three prefix families. Write $`u(i)=1^i0`$ and $`f(z)=u(|z|)z`$. The [two control descriptions](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md) and [our rejecting description](grid.md#the-actual-table) are distinct.

| Inner table | Full graphs | Ordered laws |
| --- | --- | --- |
| $`u(1)u(1)u(3)u(0)`$ | Initial acceptance, balanced graph at every scheduled image | Use its actual order, isolate named one and point masses at all levels, giving $`Q=0`$ |
| $`u(2)u(1)u(3)u(0)`$ | Stuck outside acceptance, no balanced graph | No small positive bound asserted here |
| Three-tape stream | Rejected by parity, no balanced graph | The small positive score proved above on all sufficiently long suffixes |

Given binary $n$, divide by $`2c`$, check exact square, invert the strictly increasing $S$ by binary search and test that $`j+1`$ is the corresponding prefix integer $J$ times a power of two. Here $J$ is one plus the integer with numeral $`1f(e)f(\varepsilon)`$. This takes polynomial time in the bit length. Framing uniquely parses the two fields, so these are disjoint progressions in the guess parameter. All use **the same** physical sentence and test at their own order, with no smaller-size witness admissible.

## Representation and scope

One can form each rational entry directly. Enumerate the $G$ signed terms, uniform tree completions of the modified parity system (at most $`2^m`$ choices for $`m=3q^2-2q`$), the possible deletions for the correction, and injections of the mentioned names. There are $`O_R(k)`$ names per record and at most $`n^{O_R(k)}`$ injections. The original and corrected graphs can be built in polynomial time in $n$ per choice, including the rational digit tracks whose slopes use $`O(s)`$ bits. For example, a common denominator divides

```math
 G\,2^m\,(n-1)!\,(s-l-1)\,(T^p+2G).
```

Tree choices have power-of-two counts, and each naming probability has a falling-factorial denominator. This bound uses $`O_C(n\log n)`$ bits. Here $`m=O_C((\log n)^2)`$ and $`\log G=O_C(\log n\log\log n)`$. Enumerating even the full labelled tables therefore fits $`n^{O_R(k)}`$ bit time on this sequence. This is an existence construction with a large representation.

At the parent level one table per centre set already costs at least $`\binom nk\ge(n/k)^k`$ indices. The [parent cost comparison](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/cost.md) includes symmetry compression and the separate $`2^{O(j)}\mathrm{poly}(n)`$ decision bound by simulation. The complete binary spectrum is NE-complete subject to the cited clock and compiler premises. Neither the cost of these particular probability tables nor the failure of an additive tolerance proves any cost for unrestricted deciders. The arithmetic controls witness that distinction directly. No new algorithm for the complete size problem or class separation follows.

**Review boundary.** First audit the fixed physical scan windows, including reads in the common tag and disappearance of data at the hold. Then challenge the projection of all named slots back from copies, particularly across overlaps and comparisons. A stronger precision question would ask for a uniform lower bound on positive minima beyond this counterexample. The no-inventory, sole-isolate hypothesis matters to the allowed corrections.
