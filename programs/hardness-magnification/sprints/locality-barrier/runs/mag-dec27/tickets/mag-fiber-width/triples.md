# Three raw observations can be inconclusive even with a common prefix

**Adverse test for (33) and (35).** In the [masked map](masking.md), choose the two first forms on each pair to take value one on the **other** kernel direction. For every seed, after any common adaptive affine prefix of depth $`h\le m^{1-\zeta}`$ for fixed $`\zeta\gt0`$, the following holds with probability $`1-o(1)`$ over a uniform list with exactly one collision.

> Every selection of at most three raw output bits agrees with some successful distinct list in the same prefix cell. The successful list may depend on the selection.

Consequently, no family of forbidden patterns on up to three raw coordinates, even with unlimited incidence and prefix-dependent tests, can detect every collision while preserving the successes. This includes tests adaptive in the three observations, by matching the path taken. Four bits on the repeated pair suffice. A nonnegative quadratic penalty with bounded coefficient sums also suffices. This separates two hypotheses at **quadratic** width. The argument gives no construction saving a power.

## One pair

On an unordered pair $e$ the two directions $`h_i,h_j`$ are different and nonzero, hence independent over the binary field. Choose $`\ell_i(h_i)=0`$ and $`\ell_i(h_j)=1`$, and symmetrically for $j$. This is allowed by the construction and leaves the per-input error, image count and width bounds unchanged. With $d$ the word difference, recall the outputs

```math
F_i=\mathbf1[d\in\{0,h_i\}],\qquad
R_i=\mathbf1[T_i x=z_i],\qquad
c_i=\ell_i(d)R_i,\qquad b_i=c_i\oplus F_i .
```

Equality gives $`(c_i,b_i,c_j,b_j)=(0,1,0,1)`$. For any three or fewer of these four coordinates, choose a missing one. If the missing coordinate belongs to $j$, set $`d=h_i`$. This gives $`(c_i,b_i)=(0,1)`$ and $`c_j=b_j=R_j`$. Set $`R_j`$ to the requested value on its observed coordinate, or to zero if neither is observed. Set $`R_i=0`$. The other case exchanges indices. Thus one nonzero prescribed difference, together with two prescribed block values, suffices. On a distinct pair all four specified coordinates cannot match since the two flags cannot both be one.

## A typical list after an arbitrary prefix

Put $`Q=m^2`$, $`M=m(m-1)`$ and $`p=2^{-2w+2\lceil\log_2 w\rceil}\le4w^2/Q`$. The seed, including all biases, is fixed. Use the [group removal in the masking argument](masking.md) on each prefix cell. After fixing the removed groups the remaining groups are $`10w^3`$-wise independent uniform, with each word and each block $`T_i x`$ one group. There are $`o(m)`$ removed words, which include both endpoints of every removed block.

For a uniform single collision with repeated pair $e$, both endpoints are among the remaining words except with probability $`o(1)`$ by the [cell weighting calculation](variation.md). In particular both blocks on $e$ and every block for an edge touching $e$ remain free when this holds. Two more events hold jointly with probability $`1-o(1)`$.

- Every raw bit for a pair meeting $e$ in exactly one endpoint is zero.
- Over the whole list there are at most $w$ projection hits and at most $`w^3/32`$ block hits $`R_i=1`$.

Indeed, conditional only on the identity of the unique pair, a different pair has difference uniform nonzero, giving probability $`1/(Q-1)`$ of a specified projection hit. A block has hit probability $`p`$ under uniform lists conditioned on equality on $e$, by independence of that block and those words. Further requiring no other collisions costs a factor at most two. Union bound over $`O(m)`$ incident indices for the first event. For the second use total expectations at most $`2+M/(Q-1)`$ and $`2Mp`$, then Markov. These bounds are on the original law before examining which groups the prefix removed.

## Match any requested triple

Fix such a typical list $x$ and its refined cell. The following argument works for each requested set of at most three coordinates, without a union bound over the choices.

1. Keep all the removed groups fixed. For every requested index away from $e$ and its endpoints, prescribe its two word labels and its block value from $x$.
2. For a requested index touching exactly one endpoint of $e$, prescribe its block to miss and keep its other word at the label from $x$. The target for this index is zero. We will also avoid a projection hit there.
3. Prescribe the two block values and the nonzero difference on $e$ by the one-pair argument.

All prescribed labels outside $e$ are distinct. The additional prescriptions involve at most six words outside $e$, five blocks and a difference on the two free words of $e$. Joint uniformity guarantees consistency. Under conditional uniform sampling, each pair other than $e$ with some unfixed word has uniform difference. Indeed the words of $e$ have a uniform common translate and all remaining words have the required independent marginals, since the prescriptions and two extra groups fit within the independence budget. Each remaining block is also uniform.

The chance of any repeated labels is at most $`\binom m2/Q\le1/2`$. The chance of a projection hit on a requested index in step 2 is at most $`3/Q`$ summed over these requests. The number of projection hits on pairs of fixed labels is at most $w$ from the typical list. On $e$ there is one further hit. The expected number on all other pairs is at most $`M/Q`$. For the block hits at most $`w^3/32+2`$ are prescribed ones and the remaining expectation is at most $`Mp`$. Thus by Markov the probability of reaching either rejection cutoff, $`4w`$ projection hits or $`\lfloor w^3/8\rfloor`$ noise bits, is $`o(1)`$. Every noise bit is bounded by its block hit. The union bound leaves a positive probability of distinctness, all requested answers and both cutoffs passed. Distinctness rules out double hits. This gives the required successful list with the original prefix.

## Why the quadratic penalty survives

On actual outputs $`F_i=b_i-c_i`$ over the reals since $`c_i F_i=0`$. For each pair with indices $`i,j`$ take

```math
H_e=(b_i-c_i)(b_j-c_j)+c_i(1-b_i)+c_j(1-b_j).
```

The two correction terms vanish on all actual outputs. They ensure nonnegativity even on arbitrary binary strings, as required for resetting in [equation (35)](quadratic.md). A negative product requires a negative factor, contributing one correction. The sum over pairs vanishes on every success and is at least one on any collision. Each raw coordinate occurs in just one summand, so row sums of the absolute coefficients stay bounded even after changing the center. This argument uses no cutoffs in the penalty. It explains why the quadratic comparison can apply even when an unlimited number of three-coordinate rejection tests fails.
