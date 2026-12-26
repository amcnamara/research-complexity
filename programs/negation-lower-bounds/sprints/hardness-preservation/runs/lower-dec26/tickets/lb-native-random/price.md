# Reordering the old levels without adding an agreement gate

Keep the [notation and promise table](counterexample.md#which-graphs-share-an-old-value). In particular $`h=\lfloor H/4\rfloor`$ and $`v_i=L_-+j_i`$ on $`0\le i\lt H`$. We now reserve exactly two positions per designated value. The remaining inputs can use three arbitrary increasing ranks. The main feature is that **each reserved position is contained in a single old level**, even on graphs outside the observation promises.

## An ordered partition by positive cuts

Use the following order of symbols. The three boxes are placeholders for ranks. Each $`L_i`$ or $`T_i`$ is a single position.
```math
\boxed{-},\quad
L_0,\ldots,L_{H-1},\quad
T_{H-h},\ldots,T_{H-1},\quad
\boxed{\star},\quad
T_0,\ldots,T_{H-h-1},\quad
\boxed{+} . \qquad (6)
```
The letters describe low and high **density** on the old promise. $`T_i`$ need not be higher in score than all other $T$ symbols with smaller indices.

Use the cuts $`G,F`$ and regions $`\mathcal A,\mathcal B,\mathcal D`$ of [(2)](counterexample.md#put-the-code-at-the-corresponding-endpoint-weight). Below $G$ assign the minus box. On $`F=1`$ assign the plus box. On the three middle regions use the following rules.

**On $`\mathcal B`$** assign $`L_i`$ at $`W=a_0+i`$. Assign the minus box below this interval and the plus box above it.

**On $`\mathcal D`$** assign $`T_i`$ at code $`j_i`$, sending unused codes to the plus box. This depends only on the report at $`D=D_*`$.

**On $`\mathcal A`$** use exactly the [parent extended mask](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/split.md#let-the-data-mask-tolerate-two-changes-outside-the-array) $`B'`$ as implemented on the whole cube. Let $`a_*=\alpha-h+1`$.

| Range | Symbol for $`B'=0`$ | Symbol for $`B'=1`$ |
|---|---|---|
| $`W\lt a_*`$ | $-$ | $-$ |
| $`W=a_*+j`$ with $`0\le j\lt h`$ | $-$ | $`T_{H-h+j}`$ |
| $`\alpha\lt W\lt\beta`$ | $`\star`$ | $`\star`$ |
| $`W=\beta+j`$ with $`0\le j\lt h`$ | $`T_j`$ | $+$ |
| $`W\ge\beta+h`$ | $+$ | $+$ |

Write $`\lambda`$ for the resulting symbol. All its cuts are positive at polynomial price. Indeed the table is nondecreasing separately in $W$ and in $`B'`$. Each threshold of it is a weight threshold OR the conjunction of $`B'`$ with a weight threshold. The rule on $`\mathcal B`$ is a weight threshold at each cut and the rule on $`\mathcal D`$ is a predicate of the code. For a noninitial symbol $z$ let the three local cut implementations be $`A_z,B_z,D_z`$. Use
```math
[\lambda\ge z]= F\lor (Q\land A_z)
\lor (Z\land P\land B_z)
\lor (Z\land[W\ge b_0]\land[D\ge D_*]\land D_z).
```
Outside $G$ none of the arms is active. On $F$ the output is already one. In the middle exactly one arm is active. In particular a code lookup is required only at equality. Thus a complicated reordering of the code does not assume an arbitrary equality gate.

By the [old middle-level formulas](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/split.md#spread-the-two-comparable-values-over-two-intervals), on $`L_i`$ the old rank is $`v_i`$. On $`T_i`$ it is also $`v_i`$. For the left interval of the table this uses $`j_{H-h+j}=B_0-h+j`$ and for the right interval $`j_j=j`$ for $`0\le j\lt h`$. Conversely each input of $`\mathcal C_{v_i}`$ lands in one of $`L_i,T_i`$, with $`L_i`$ precisely the lower-density possibility. This uses no invariance of $`B'`$ on arbitrary graphs. By [(3)](counterexample.md#every-actual-reset-lies-in-the-open-interval), all actual reset graphs land in the star box for every labelling.

## Replacing boxes and accounting for the exact price

For each box independently supply an increasing integer rank with $`\ell_-,\ell_*,\ell_+`$ available values starting at zero. Replace the box by that many positions, assigning the value of its supplied rank within the box. Number the resulting positions from zero. The rank is increasing by the order in (6) and monotonicity of each supplied rank. If their cuts are polynomial positive, then so are the new cuts. At offset $t$ of box $z$ take
```math
[\lambda\gt z]\lor\big([\lambda\ge z]\land[\rho_z\ge t]\big),
```
where $`\rho_z`$ is the supplied rank. This gives
```math
2H+\ell_-+\ell_*+\ell_+ \quad\text{available values}. \qquad (7)
```
Each value identifies a single old level or a single supplied level. Use that test directly on the requested projection. **No guard, extra gate, or simultaneous price over projections is needed in an agreement test.** It is enough that a supplied test be correct on its assigned subset. The required price is at most the maximum of the individual prices.

The reader sees the old value and thus knows the two labels in (6) with their new offsets. The [same 625 trials](counterexample.md#the-graph-is-fixed-before-any-coins-are-drawn) decide between them with success at least $`3/4`$ for every fixed input. Behavior inside the boxes is never queried under a designated promise.

In particular use the HALF-CLIQUE answer itself as the zero or one rank in each box. Then all box tests are constants. There are $`2H+6\le K`$ available values eventually. Every actual reset has loss $`-1`$, since the two inputs are in the same box with opposite answers. This version is permitted by the question about agreement prices. It makes **no polynomial bound on the cuts** involving the native answer. It uses no circuit for computing that answer. The [separate construction with polynomial cuts](counterexample.md) needs more levels.

## A price threshold even without using full old levels

For a fixed $N$, let $`P_{\rm sep}`$ be the maximum, over projections, indices and the two density cases separately, of the minimum price for a positive agreement test on that part of the projected promise $`\mathcal C_{v_i}`$. Empty parts cost zero. This number is bounded by the price of the parent's tests on its designated levels. It is also polynomially bounded independently of the choice of old outer ranks by the [three middle-case tests](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/selection.md#constructing-the-starting-rank) with the [split offsets](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/split.md#spread-the-two-comparable-values-over-two-intervals).

For unpriced cuts one can ensure that the two positions $`L_i,T_i`$ are **exactly** those two promise parts. In the left interval of the table use the minimum of $`B'(\sigma x)`$ over all permutations in place of $`B'`$. In the right interval use the maximum. Both are increasing, and the table stays ordered across the interval boundaries. This has no effect on any promised input. An input assigned $`T_i`$ in the left interval now passes the mask at every relabelling, and one assigned $`T_i`$ in the right interval fails at every relabelling. The other two regions already had invariant assignments. Thus the asserted equality follows. No polynomial implementation of these two extrema is invoked.

Consequently **for every fixed cap $`N^A`$ covering $`P_{\rm sep}`$**, even with no slack in that cap, the example with answer bits in the boxes works. In the class where the output is constant on each of the two parts of every promise, this is the minimum possible agreement price. Each part must lie in some output level, so that level's test supplies the corresponding part test. We do not require the two outputs to coincide across different indices.

This proves a counterexample to the universal assertion at fixed polynomial price. It works for all sufficiently large fixed degrees and in particular for any cap already paying for the designated old agreement tests. It does not assert that a specified smaller cap, such as exactly $N$ gates, covers $`P_{\rm sep}`$. Allowing outputs that vary within a density case may change that minimum.
