# One small outer lift for the convex hull of many order arrays

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · adverse result.** There is a convex subfamily of the [direct mixtures](../../../../MODEL.md) for which the optimal total cost is $`\Theta(D\log D)`$. A point $`Q=\{0\}`$ suffices. It contains the chosen pure anchor and factorially many arrays at **each** of the successive stages of [the flag test](flags.md) at `69ec92a07b346b2de3e70ae309c6d63206fe70d2`. Their logarithmic counts retain the leading term. Allow **arbitrary real mixtures** of all these arrays across stages and with the anchor. The support is exactly zero, with containment of every losing word as well as every tie. No extra guard mass is mixed into the stage prices.

The control realizes the large successive drops in active dependencies with one affordable lift. It invalidates the attempt to raise the order using just those drops and this many order choices, even taking their whole convex hull. Removing the restriction on orders already costs $`\Omega(n^3)`$ **with a common negative optimum**. Changing optimizers in the unrestricted problem remains open.

## 1. A large family of orders

Use [the same masks, markers, selectors and word convention](flags.md#1-several-tests-on-the-same-selectors). Thus $`r=\lfloor n/12\rfloor`$ and the fixed bank of $r$ fillers can be any prescribed anchor. For any fixed number of stages $L$ take

```math
    t=\lfloor r/3\rfloor,\quad s=\lfloor\sqrt r\rfloor,\quad
    g=\lfloor r/(3Ls)\rfloor,\quad m=gs .
```

In a stage, sample one of the $g$ groups uniformly and a uniformly random ordered pair of distinct positions $i,j$ in that group. Include $`i^+,j^-`$, the fixed fillers of the stage and one label from each of the $t$ selectors. At selector $a$ include the real label if $j$ precedes $i$ in its order for that group and the dummy otherwise. In particular either label has probability $`1/2`$. A stage price means this exact average. The order choices are specified first, independently for each group and selector.

**Four classes.** Fix a coloring of the $s$ positions by four ordered colors for each selector. Require that on every three distinct selectors each specified triple of colors occurs at least $`s/128`$ times. Such a set of colorings exists for all sufficiently large sizes. Give every position an independent uniform color for each selector. For any prescribed triple of colors the count $X$ has

```math
   \Pr(X\lt s/128)\le 2^{s/128}\mathbb E[2^{-X}]
           =2^{s/128}(127/128)^s.
```

This decreases exponentially in $s$. There are only $`64\binom t3`$ tests. Fix one successful choice and reuse it in every group. No randomness is used in the lift.

**Short blocks.** Place the colors in increasing order. Divide each color in each selector into fixed ordered blocks of size at most $`\lfloor s/2^{20}\rfloor`$, filling all but a possible last block in that color. Allow every permutation inside every block. There are at most $`2^{21}+4`$ blocks per selector in a group for large $s$. The number of permutations lost as a ratio is at most the number of strings of length $s$ over that alphabet, by the multinomial coefficient. Thus the number $`N'`$ of retained arrays **per stage** satisfies

```math
         tg\log_2(s!)-O(tm)\ \le\ \log_2 N'\ \le\ tg\log_2(s!).
```

All these arrays still have identical individual label frequencies within each stage. At each node the number of cheap exceptions in [the active-rank proof](flags.md#3-how-much-rank-is-necessary) is at most $`\sqrt{(s!)^{tg}}`$ for a sufficiently small rank constant at the counting budget. Hence that proof applies at every level even after this restriction. In particular the order of the lower bound holds after arbitrary redesign of $Q$, already by the support count at one stage.

## 2. Information needed for the outer lift

We construct a compact set of auxiliary coefficients for each stage. Only its use certifying losses at the specified mixtures is required. For a given order write $`d_{ai}`$ for the rank from zero of position $i$ in selector $a$ within its group. Include the **product of the permutation hulls** of the consecutive ranks in each short block, separately for every selector and group.

All probabilities involving fillers, unused labels or just position labels are fixed. The joint probabilities of the real label of selector $a$ with $`i^+,i^-`$ are respectively

```math
              \frac{d_{ai}}{gs(s-1)},\qquad
              \frac{s-1-d_{ai}}{gs(s-1)} .
```

Use complements for the dummy. Each probability is nonnegative throughout the product. The two labels of a selector never occur together.

For two distinct selectors $a,b$, write $`z_{ab}`$ for the probability both real labels are present. Reversal of the ordered pair exchanges real and dummy for every selector. So both dummies also have probability $`z_{ab}`$ and either specified mixed pair has probability $`1/2-z_{ab}`$. Use just one interval variable for $`z_{ab}`$, independently for every selector pair. Center it at the actual value for one fixed retained template array. Give it radius $`2/2^{20}`$ and clip to $`[0,1/2]`$.

For a given selector, changing its order can affect an orientation only inside a block. The probability of such a pair is at most $`(\lfloor s/2^{20}\rfloor-1)/(s-1)\le 2^{-20}`$. The union bound on two selectors proves that all the true values are included. At any vertex choice of the rank lists, replacing the corresponding true pair statistics by **any** points of the intervals therefore changes each signed pair probability by at most $`4/2^{20}`$. A signed pair here means one chosen label from each of two selectors.

## 3. Why all word inequalities survive

Evaluate the loss by the affine expression in these singleton and pair statistics. It suffices to take rank lists at their vertices and arbitrary interval values, then use convexity. Let $j$ denote the hit count. For modes other than $`(0,1)`$ the loss is the expectation of $`\binom j2`$ or $`j+\binom j2`$. Every coefficient used is nonnegative.

For mode $`(0,1)`$ the loss uses $`1-j+\binom j2`$. If the word contains a fixed included filler or both labels of some selector, extract one deterministic hit. Pair statistics between this hit and each other label sum to that other label's marginal, also after the replacement. For a full selector this follows from the complement rules, including the mutually exclusive labels and the position formulas. The remaining expression is just the sum of pair probabilities among the other selected labels. Thus it is nonnegative.

Otherwise write $b$ for the number of selected single labels of selectors, one per distinct selector. For zero or one of them the replacement has no effect. For $`b\ge2`$ we prove the following lower bound on the actual average before replacement, for **any** choices on the positions,

```math
                   \mathbb E[g_0(j)]\ge
                   \frac{\binom b2}{3\cdot65536},\qquad
                   g_0(j)=(j-1)(j-2)/2 .                         \qquad (1)
```

For a selected dummy reverse its order and the order of its colors. Now its selected label is present exactly on a backward pair in that oriented order. In every group, for any two or three oriented orders, each of the four sets of positions having the same specified oriented color in all those orders has at least $`u=\lfloor s/128\rfloor`$ members. This follows from the triple property, also for two selectors by taking a third.

**Two selected labels.** Choose $u$ positions in each of the four sets. Take a quadruple $A,B,C,E$ from the sets in order. The backward ordered pairs $`(B,A),(E,C)`$ give two selector hits. For their losses to vanish, both $`B^+`$ and $`C^-`$ must be off. But then the forward pair $`(B,C)`$ has zero hits and loses one. Each of the $`u^4`$ quadruples thus costs at least one in the sum over its three pairs. A given ordered pair occurs at most $`u^2`$ times, as the three roles use distinct pairs of colors. The average in the group is at least $`u^2/(s(s-1))\ge 1/65536`$ for large $s$.

**Three or more.** For each triple of selected labels there are at least $`u^2`$ ordered pairs in the group hitting all three, from the last common color to the first. If $Y$ selector labels are hit, then pointwise $`g_0(j)\ge(3/b)\binom Y3`$. For $`Y\le2`$ this uses only nonnegativity. For $`Y\ge3`$ use $`j\ge Y`$ and $`g_0(Y)=(3/Y)\binom Y3`$. Average and sum over triples to get at least $`(3/b)\binom b3/65536`$. This implies (1).

The total possible loss of margin is at most $`(4/2^{20})\binom b2`$, strictly smaller than (1). This proves validity for all words. In particular the intervals are safe even though a box of pair statistics need not enforce joint realizability.

## 4. One outer lift and a failure test

The permutation hull of $h$ consecutive ranks costs $`O(h\log(2h))`$ real inequalities by [Goemans, Theorem 3 and the stated sorting bound](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4). Thus each stage uses $`O(tm\log(2s)+t^2)`$ inequalities including the intervals. For an explicit way to keep the same column factors, take fixed preimages of all retained arrays in this product lift. Each word's affine loss from section 3 is a nonnegative linear combination of the product slacks and a nonnegative constant by duality. These coefficients are the fixed column for that word. The slacks and one unit are the row. Use separate slots per stage, one more for the anchor and combine rows by the actual convex weights. Equal prices may use different representations. There is no error, sampling or lower bound on any positive weight.

For clarity, take $`Q=\{0\}`$ at cost zero. With the resulting row coefficients $`c_\lambda`$ the outer lift has $`z\ge0`$ and equations

```math
                    u_\lambda(y)+c_\lambda^\top z=0
```

at the retained stage arrays and the pure anchor. These equations use only actual mixture prices. The column factors witness every word in the image. All the requested convex mixtures have upper bound zero, attained at the common zero word. Intersect the image with $`[0,1]^D`$ if compactness is wanted. The total is $`O_L(D\log D)`$ including this box. Extra optimizers are permitted. By [the polar conversion](outer.md#2-one-exceptional-vertex) these compact outer bodies give one polar per size at the same order of cost satisfying the ray requirement on the indicated subfamily. Section 3 of [flags.md](flags.md) and its polar argument only use the indicated orders, earlier winning columns and their mixtures. Thus large successive drops in dependencies really occur at this cost.

**Why the interval proof cannot cover all orders.** Take two aligned real selector orders and set their joint real probability independently to zero as if the second order were reversed. Select both real labels and only the positive position label of a first-ranked position, with no fillers, in mode $`(0,1)`$. If that position comes first in both lists in its group, the value is $`-1/(gs)`$. This is an inconsistent auxiliary point. No actual mixture has negative target loss.

There is a stronger barrier. Allow every order and suppose a common point of $Q$ wins on the following list in a single stage. For each binary vector of length $t$ let the selectors follow one common order or its reverse according to their bits, in every group. The selector pattern on a random ordered pair is the vector or its complement with equal probability. Use words selecting one label on each of three selectors, no positions and no fillers, in mode $`(0,1)`$. At the common point, by interpolation if necessary, the entries are exactly the four-column tests of [KERNEL](../om-kernel/triples.md#four-columns-per-triple) at `9d84989ccc4c1601f8964398bae3daea0d3bc1ea`. Hence the width is at least $`(8/5)\binom t3`$. Briefly each row has one positive entry per triple. A positive rectangle fixes all relative signs within each connected component of its triples. Component sizes $`v_i\ge3`$ give at most $`2^t/\prod_i2^{v_i-1}`$ rows and $`\sum_i\binom{v_i}3`$ columns. Use $`8\binom v3\le5\cdot2^{v-1}`$ and bound the sum of the powers by their product. The resulting cubic lower bound for a common point allows the actual problem to use different optimizers.

## 5. Comparison and verification

[GLUE](../om-glue/guards.md) at `030a34dff8e0aeddd695a820316593ee68c6f1b9` pays a convex family using a separate guard distribution and a uniform cross pair, including many changes of negative optimizer. Here the stage price has only the uniform ordered pairs. The restriction is on the selector orders, and a point suffices even for the whole convex hull across stages. [The common-point comparison there](../om-glue/pairs.md) at `21a667b98197f606cb8be5d316ee58a791c94bf0` changes the cross-pair law. Here the cubic obstruction keeps the position-pair law fixed. The present result concerns the subfamily only. The entire original simplex contains every pure mask, making a common point exponentially expensive by [the subset test](outer.md#3-the-cost-after-deletion).

For the external cost I checked the Goemans preprint and [the previous verification](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-fan/review.md#order-ratios-and-heights) at `e3025eedbe3e319c083029bb0b8dabd841e366d2`. I use the stated Ajtai–Komlós–Szemerédi size bound as an external input. Local program, semantic and academic comparisons included permutation hulls and sorting relaxations and both citation directions for `10.1007/s10107-014-0757-1` and `10.1145/800061.808726`. The [snapshot limitations](outer.md#6-scope-attribution-and-checks) apply, including empty S2AG reference lists. Priority, edition differences and independent checking remain open.

[Blocks.lean](Blocks.lean) uses twice the loss for the integer lemmas. It checks the four-position obstruction, the simultaneous triple inequality and constants, including the exponential base. All six declarations use at most `propext`, `Classical.choice` and `Quot.sound`. [blocks.py](blocks.py) uses four colorings of 64 positions, 128 oriented triple bin checks, 4,096 joint rank checks and 36,864 entries on selected position words over all selector label choices and all possible mode offsets, including 784 ties. It checks the sign of the failure example. The finite fixture allows adjacent swaps inside a color to test the gap, since the asymptotic short blocks have no nontrivial permutations at that size. Coloring existence, counting, duality and the general all-word proof are hand arguments.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer
python3 -B "$d/blocks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Blocks.lean"
)
```
