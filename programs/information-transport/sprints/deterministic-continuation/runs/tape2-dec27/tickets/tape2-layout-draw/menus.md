# One bit per literal pin and the cost of a menu

Use the [paired draw](pairs.md). The following is the **second collection** of tests in that construction. It covers all menus specified after the law and seed are known. The sampler never enumerates the menus.

## Guarantee

Fix a machine $i$ and cap $a$ as in [the original finite cover](tables.md#finite-cover). Keep the same ordered mask copies and arbitrary site-specific symbols. Allow any $`0\le p\le H`$ and any integer $h\ge1$. On each comparison input a rule specifies a menu of at most $h$ genuine points from permanent marker arrival through halt. This assignment is fixed before the extra draw. The menu can differ on different inputs.

For a target to qualify, choose **one** point of its own menu, a layout there and at most $p$ actual literal pins. Every word of the named weight profile agreeing on the pins must reach a single point of its own menu realizing the target's required data. These are its state, relative strip placement, orientations, codes applied to the comparison mask and initial symbols on the exterior scanned by the target. This is [condition 3 in the parent](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/trace.md#what-counts-as-an-eligible-cut) without further products. A different target can use a different point of the same comparison menu. No index is supplied to the machine.

Call a target a failure if it has such a witness with fewer than $`T_i=ZQ/(2^{24}i)`$ remaining moves or fewer than $Z/1024$ distinct physical edges each crossed at least $`u_{i,a}=Q/(2^{30}ia)`$ times after that point. Count the target once, choosing one witness if there are several. On the list of $2^H$ distinct targets,

```math
\#\{\text{failures}\}\lt 16384ia\,h\,2^p . \qquad (1)
```

Thus one designated configuration, $h=1$, permits even a fixed fraction of $H$ pins strictly below one while retaining an exponentially small failure probability. The **base** case $h=1$, $p=0$ retains the smaller $4096ia$ hit bound from the first collection. The [comparison schedule](prices.md#sharpness-for-the-paired-list) shows the loss for a long list is necessary.

## One auxiliary comparison

Fix any menu rule and the failing targets $X$ on the selected list. For $x\in X$ let $I_x$ be the interval of offsets scanned from its chosen point. As before we count positions before steps and use the cut head as origin. An immediate terminal rejection common to the pinned slice is impossible by the [literal completion bound](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/literals.md#every-small-restriction-has-a-cheap-positive-completion), since $H=o(Z)$. Thus $`0\in I_x`$.

At each such offset write down the symbol predicted by this target's description as a **function on the whole paired cube** $C$. An exterior symbol gives a constant. A strip symbol is constant or a function of just one free pair orientation. The latter bit can occur at most $2a$ times in the scan interval, since its pair consists of two coordinates in one logical row. Evaluation of this function away from the pins is purely formal. It need not describe any actual cut on an incompatible word.

For two targets compare these functions on the overlap of their scan intervals. Call a site different if the functions differ somewhere on $C$. For a uniform auxiliary orientation $Y$ in $C$, if there are at least $32aH$ different sites then

```math
\Pr[\text{all predicted symbols agree at }Y\text{ on the overlap}]
\le 2^{-4H}. \qquad (2)
```

A disagreement of two constants makes agreement impossible. At any other different site, equality of the two predictions forces at least one of the involved bits once the other, if any, is specified. Two different functions of the same bit can agree on at most one bit value. With distinct bits a nonconstant binary-input function is injective. The two maps may use different symbol pairs in the work alphabet.

Greedily select sites depending on disjoint sets of orientations. Each selection drops at most $8a$ sites including itself, since it uses at most two bits, each appearing at most $4a$ times between the two descriptions. This gives $4H$ disjoint tests. In a satisfying orientation delete one forced bit per test. The other bits uniquely recover it. Counting proves (2) without treating repeated observations as independent.

Declare $Y$ bad if **some** such pair agrees on its entire overlap at $Y$. Since $`|X|\le2^H`$, the bad fraction is at most $`2^{-2H}`$. The witness choices for the targets were made before this auxiliary experiment. No union over all possible rules or layouts is used in (2).

## A single menu point on a good comparison

For any nonbad $Y$ take all targets whose pins it satisfies. Assign each to one point on the menu of $Y$ that realizes the predictions on **all** its scan offsets. Consider one nonempty group. Within it any two descriptions agree as functions on $C$ at all but fewer than $32aH$ sites of their common scanned interval. Indeed they agree at $Y$ there because they refer to the same configuration. The choice of this point can be different from the cut on any of the targets themselves.

Choose a target whose interval reaches farthest left, and one reaching farthest right. Use their predicted functions respectively on the negative and nonnegative offsets through these extrema. Call the combined function at an offset $g_j$. For each target $x$ in the group its own predictions on $I_x$ differ from these combined functions on fewer than $64aH$ sites. This follows by comparing with the two extremes separately. These functions are used to **describe** the strips. The execution to be replayed is always that of $x$ with its own witness.

Take two formal inputs in $C$, setting every left free endpoint to zero in one and to one in the other. Every free logical cell displays both values. Frozen cells have just their fixed value. For each strip of the left or right extreme meeting its designated half, use its full physical start $s$ and form the two arrays of $g_j$ evaluated on those inputs over

```math
s-Q\le j\lt s+2Q.
```

Pad beyond the combined interval arbitrarily. These arrays use the **combined** functions also across the origin. There are at most $2aM/Q$ strips, including possible portions, so their padded slots cost at most

```math
(2aM/Q)\cdot 2\cdot 3Qi=12iaM\le396iaZ\quad\text{bits}.
```

This is the entire shared table. There is no head-coordinate or exterior-length field, even if the total continuation is arbitrarily long.

## Recover each target's own local data

For each target $x$ in this group describe its own strips in the following way. Keep every one of the $F$ frozen coordinates of $C$ and the actual pinned literals fixed in the product to be constructed. The frozen locations and values are known from $C$.

1. Omit completely unscanned strips. At most two strips meet $I_x$ only partially. Fix the whole logical rows of those partial copies at cost at most $2Q$ bits and treat those physical copies as exterior.
2. For any fully scanned strip meeting a strip portion used by the extremes, give that portion's slot and the displacement of the target strip's start from its full start $s$. This displacement has magnitude less than $Q$. The whole target strip fits the stored window. Give row and orientation as well. The order and all this information cost $`O(naM/Q)=o(Z)`$ bits. At each site, except for the fewer than $64aH$ differing sites over the whole target interval, the two arrays yield the target's two code values, ordered using its **own** logical coordinate on the two formal masks. For a frozen coordinate only its one used symbol is needed. Correct all differing sites here by giving their positions in the target strips and their actual code pairs.
3. In a fully scanned strip meeting no such portion the combined functions are constants. Each site whose target function varies on $C$ is therefore among the differing sites. Fix each corresponding logical bit at its actual value. For a free coordinate with constant output on $C$ the two symbols already agree. These strips can now be treated as exterior.

The addresses for individual corrections are within an enumerated list of copies or the logical rows and cost $O(n)$ each. Together with $p$ pins this adds $`O(naH+np)=o(Z)`$ bits, since $`a\le Q/n^2`$, $`H=O(Q\sqrt n)`$ and $`Q^2=O(Z)`$. The two formal evaluations do not require any genuine comparison configuration outside the pin condition. The two array evaluations are enough because a physical code uses just **one literal**. In particular if two different logical positions happen to agree throughout $C$, decoding still recovers the target's symbol separately for both bit values at each free position.

Use [the shift and local lists](tables.md#why-failures-give-these-short-records) on the fully scanned strips retained in item 2. Entries are again across internal strip edges. A landing at halt and the starting head are handled by keeping the corresponding blocks. The same counts apply, including the case of few heavy edges. The total record length per word is bounded by

```math
(1/32+1/256+1/1024)Z+o(Z)\lt Z/24.
```

For every shared table enumerate the products defined by these records, keeping only products of size at most $`2^{M-Z/5}`$. This defines the second test collection of [the paired sampling lemma](pairs.md#keep-every-label-well-supplied) before selecting the list. Arbitrary slot order, contents, overlap and padding are allowed in this count. Invalid records can be dropped. All frozen literals are imposed block by block. **Do not impose the opposite-pair equations on the product.**

The product for $x$ contains $x$. For a mixture, possibly outside $C$, its row weights and pins guarantee a genuine menu point for the original witness of $x$. In particular this supplies the exterior and the initial state. Omitted scanned strips have fixed symbols under the additional literal conditions. All used code values of the retained strips are exact by item 2. The [visit replay](tables.md#why-the-size-filter-keeps-this-record) therefore forces rejection of the whole product. The same synthesis bound shows that its size passes the filter. We have covered every target of this group by **one** table test and hence the group has fewer than $`r=16384ia`$ members.

## Charge each failure once

Every target has probability at least $`2^{-p}`$ of compatibility with the auxiliary $Y$. For a nonbad $Y$ at most $h(r-1)$ targets can be compatible, by assigning each just once. Even allowing all targets on a bad $Y$ gives

```math
|X|2^{-p}\le h(r-1)+2^{-2H}|X|
\le h(r-1)+2^{-H}\lt hr .
```

This proves (1). The auxiliary comparison is only a counting argument over a fixed cube after the rule is chosen. No coins beyond the original draw label are needed.

[Collision.lean](Collision.lean) proves disjoint selection, the forced-bit injection and the final incidence bound with finite integer counts. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. Reducing tape overlaps to those hypotheses, correcting the arrays, counting descriptions and the machine replay remain hand proofs.

[overlap.py](overlap.py) checked all 21 one-bit or constant maps on three bits into three symbols, giving 24 satisfiable disagreement tests after identifying equal tests with the same variables. Among 20,474 combinations through four sites, treating every occurrence as independent failed 3,736 times. The disjoint-variable bound held throughout. There were 536,238 finite incidence checks with three targets and five auxiliary comparisons. The window test placed 672 overlapping and 336 uncovered strips against two clipped descriptions with gaps, reversal and repeated logical bits. It made 3,784 site corrections. At all free positions of overlapping strips it verified both decoded symbols separately, including values needed on mixtures outside the paired cube. These are checks of representation and counting, with no claim of machine reachability for arbitrary synthetic arrays.
