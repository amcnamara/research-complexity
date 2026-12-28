# A background ceiling and two growing classes

SYNTH · [Main argument](classes.md) · [Score inequalities](Ceiling.lean) · [Controls](ceiling.py)

## Any fixed ceiling strictly below the high promise

For the **bit conclusion** in [condition (2)](classes.md#statement), replace the bound of half by any fixed $`h\lt 2/3`$. One procedure works without even knowing $h$. Keep the fixed bounds on dimension and the sum of powers of excess outside the comparison sets, the same scalar assumption, fixed table and costs. The comparison sets remain analytical and require no implementation. This includes the case of just finitely many exceptional lengths per block.

Use the same tests, row accuracies, caps and enumeration as in [the common fit](classes.md#a-common-fit). In test $i$ let $`L_i=f_{k,\theta}(1/3)`$ and $`U_i=f_{k,\theta}(2/3)`$. Write $`W_{i,r}`$ for the estimated retained weight and $`T_i`$ for the estimated overflow, both clipped. Use the larger of two scores as the decision, breaking ties by a fixed rule.

```math
Y_r=\max_i 2^{-i}(W_{i,r}-L_i)_+,\qquad
Z_r=\max_i 2^{-i}(U_i-W_{i,r}-T_i)_+ .
```

Here $`Y_r`$ favors the high promise. Omitted tests give zero. All added arithmetic is polynomial under the same caps. By [calibration (7)](classes.md#from-a-uniform-sample-to-every-promised-position) and monotonicity of the binomial tail, at a low coordinate every fixed term of $`Y_r`$ vanishes uniformly in the limit. At a high one the same holds for $`Z_r`$. Since each unweighted term is bounded by one, the geometric tail proves uniform convergence of the wrong score to zero over all promised coordinates, including on blocks with no structural guarantee.

Choose in the proof a rational $`\max(h,1/2)\lt \theta\lt 2/3`$, and use $`\gamma=(\theta-h)/2`$ in the same independent comparison, joint transfer and residual hit bound. With $k$ large we can also make $`L_i\le1/16`$ and $`U_i\ge15/16`$ by variance. Take the resulting fixed test with estimated overflow at most $`1/4+o(1)`$. The two unweighted scores at that test have sum at least

```math
U_i-L_i-T_i\ge 5/8-o(1).
```

[Ceiling.lean](Ceiling.lean) checks these inequalities under the indicated calibration bounds. Thus the correct score eventually dominates. This also works when the ceiling is only a limiting upper bound strictly below $`2/3`$, by increasing it slightly. In particular the yes and no scores solve the original bit question.

The stronger **positive excess** conclusion of the main argument continues to hold for comparison sets of measure at most $`1/2+o(1)`$ uniformly in the block. For each fixed mesh threshold $`\theta\gt 1/2`$ the ceiling is eventually at most $`(\theta+1/2)/2`$. Apply the overflow proof with $`\gamma=(\theta-1/2)/4`$. Use the original fit for the estimate. Both outputs can share the same measurements.

## What breaks at the endpoint

Consider two fixed CLOCK tables. At each $`r\in[N,2N)`$ compare the first $N$ bits lexicographically with the first $N$ bits of the infinite alternating word $`1010\ldots`$. Accept on strict inequality in the smaller direction. At $`r=N`$ the first table instead rejects everything and the second accepts on weak inequality in that same direction. Geometric halving, conversion of the leading power of two to unary by doubling, and one scan have a fixed linear clock. Use [paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) and a default at zero.

Every ordinary prefix set is the same and has measure $`\lfloor 2^N(2/3)\rfloor/2^N`$. The exceptional fractions are zero versus $`\lceil 2^N(2/3)\rceil/2^N`$. The two required answers differ. An ideal family consisting of the ordinary set repeated everywhere has dimension zero, ceiling $`2/3`$ and total outside mass at most $`2^{-N}`$.

Couple the common samples of every fixed test on the two tables. The probability of a tie with the alternating prefix at some position is at most $`k2^{-N}`$ by individual uniformity. Off this event the ordinary candidates are either all absent or all present. In the former case both lists are empty. In the latter case their sizes are $`N-1`$ and $N$ and both overflow for large $N$. All retained weights and both overflow probabilities agree up to $`k2^{-N}`$. Thus no fixed test here forces a separating margin at the endpoint.

Even the specified **unweighted raw signed ranks** before subtraction have this agreement. For a nonzero Walsh row each sign occurs $`N/2`$ times. In the list missing the first candidate, to realize rank $j$ of a tuple of size $l$ exclude that candidate, the first $`j-1`$ remaining positions and the last $`l-j`$. This removes at most $`l\le b\lt N/2`$ positions in total. Both signs remain attainable and an extra distinct length exists since $`N-1\gt b`$. The full list allows the same choices. At row zero only the positive sign occurs on either list. For the fixed outer grid $q$ the disagreement probability increases to at most $`2q^2 k 2^{-N}`$ by a union bound on the sliding words. These are bounds on probabilities for the indicated observations. They give no limitation on reading the source, changing the selector, or using a more accurate measurement. Indeed the source bit here is easy.

## Two comparisons at logarithmically many groups

Use $`N=2^J`$ and label lengths by $`g=r\bmod J`$. An optional single exception may be full or empty. The following ordinary events are on actual prefixes. All inspected positions fit below $N$ eventually. The fixed deterministic tables compute the length by halving, the label by polynomial work in $J$, then scan, with the same linear normalization as above.

**Independent columns.** Accept on bit $`x_g`$ as in the [fixed sources](https://github.com/amcnamara/research-complexity/blob/e530fe9fbee73208319299afaa01d54546a4c43e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-groups/slots.md#two-actual-tables). The ordinary VC dimension is exactly $`\lfloor\log_2 J\rfloor`$. There are only $J$ different sets, and to shatter $m$ points when $`2^m\le J`$, fill $`2^m`$ columns of their bits with all binary columns of height $m$. With $k$ independent observations the probability that some column is all ones is

```math
1-(1-2^{-k})^J\longrightarrow 1 .
```

The ordinary signatures have $`2^J=N`$ possible values. Hence [the joint transfer (5)](classes.md#transfer-the-entire-signature-sequence) with even one increment between samples transfers this limit at fixed $k$. Some entire group passes every threshold up through unanimity. Its multiplicity grows like $`N/J`$, so every fixed cap overflows with probability tending to one. Here the issue is already present for independent samples. This differs from [the half sets on lines](lines.md), where even exact individual laws fail to transfer the simultaneous event from independent samples. The earlier [paired test](https://github.com/amcnamara/research-complexity/blob/afba209f14d34a4470d1edfdfe2fda84f840193c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-groups/pairs.md#exact-target) handles independent columns by flipping the indicated bit in its partner. The [finite test for arbitrary groups](https://github.com/amcnamara/research-complexity/blob/e530fe9fbee73208319299afaa01d54546a4c43e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-groups/threshold.md#matching-positive-observations) still has growing direct branch cost.

**Independent columns on a rare region.** Let $`s=\lceil\log_2 J\rceil`$. Use $s$ initial bits to define a gate $G$ of all zeros, of probability $`\beta=2^{-s}`$. Outside the gate accept on the next bit $`x_s`$ and inside it accept on $`x_{s+1+g}`$, with indexing from zero. Each ordinary fraction is half. The same shattering argument on $G$ gives exactly the same growing dimension. Yet a single set

```math
B=G\cup\{x:x_s=1\}
```

contains every ordinary set and has measure $`1/2+\beta/2`$. Use it at every length. The relaxed ceiling therefore gives the uniform positive excess conclusion with any fixed number of exceptions. The proof needs no identification of the gate.

This example separates the relaxed ceiling from the exact half condition (2), even allowing **any** fixed exponent $a$ and dimension bound $d$ in (2). Suppose such comparison sets existed on arbitrarily large blocks. For each group choose an ordinary representative with outside error at most $`(2CJ/N)^{1/a}`$, by averaging over at least $`N/(2J)`$ occurrences eventually. Since the true set has measure half and the comparison set has at most half, their symmetric difference has measure at most twice that error. Conditional on $G$ their disagreement is at most

```math
2(2CJ/N)^{1/a}/\beta=o(1).
```

Fix $`m=d+1`$ and choose $`2^m`$ distinct groups. Draw $m$ independent inputs conditional on $G$. The true columns on these inputs realize one prescribed ordering of all binary columns of height $m$ with probability $`2^{-m2^m}`$, a fixed positive constant. By a union bound on the $`m2^m`$ cells, with probability $`1-o(1)`$ the chosen comparison sets match every cell. Both events therefore occur together on some inputs. They must be distinct, and the comparison sets shatter them, a contradiction.

The number of groups and even the exact ordinary VC dimension are identical in these two examples, while the simultaneous sample test has opposite behavior. Neither comparison resolves arbitrary unrelated groups under the fixed deadline.
