# A single translation and a single line suffice at the endpoint

Independent CHECK of the upper orders in [the four-cell comparison](https://github.com/amcnamara/research-complexity/blob/77dfa8d7162dc0c30661dc85a6c04cb8dccb935a/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-simplex/simplex.md) and [the transition](https://github.com/amcnamara/research-complexity/blob/77dfa8d7162dc0c30661dc85a6c04cb8dccb935a/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-simplex/transition.md). The construction below makes one deterministic translation choice for each plane. It adds tuples from just one pair of target cells, and works down to $`n=1`$.

Let $P$ be uniform on all words in $`D=\{000,001,010,100\}`$. We also use $D$ for that word event. Write $`\delta=1/4-\epsilon`$ for $`1/100\le\epsilon\le1/4`$. Both $P$ and the uniform word law on an affine plane have probability $`2^{1-3n}`$ at every word of their respective supports. Counts below refer to numbers of negative signs.

## Uniform laws on count fibers

A row counts negatives over specified blocks. It is affine in the visible signs since the indicator of a negative sign is $`(1-x_i)/2`$. For any retained **realized** tuple $y$ of row counts $Y$, use one paid label with normalized exponential score

```math
 -L\sum_j(Y_j-y_j)^2,\qquad
 L=(3n+10+\lceil\log_2 n\rceil)\ln 2.
```

This remains quadratic after fixed sign flips. Each inside word has weight one and each outside word has weight at most $`e^{-L}`$ by integer spacing. The TV from the uniform conditional on that tuple equals the normalized outside mass and is at most $`2^{3n}e^{-L}\le1/(1024n)`$. Convexity gives this same error for replacing all ideal labels at once. Flatten all indices and assign probabilities before drawing the label. All conditioning is used to calculate these probabilities.

For a direct construction split $D$ equally into the two pairs $`\{000,100\}`$ and $`\{001,010\}`$. With bits indexed from the **right**, the first pair fixes the first and second block counts even. The second pair fixes their sum odd and the third even. For the affine control $`\{000,011,101,110\}`$ take the single even total count. In each group keep the allowed count tuples with all rows within $`40\sqrt n`$ of their fair means and weight by conditional frequency within this window, times the original group probability. The loss per group is at most $`4\cdot2\cdot3/6400`$ by the density bound four, two rows at most, fair variances at most $`3n/4`$ and Chebyshev. Including finite replacement gives TV below $`1/100`$. The affine list has length at most $`80\sqrt n+1`$. The two-pair list has length at most $`2(80\sqrt n+1)^2`$, sufficient for $`\delta\ge1/256`$.

## Keep a fixed amount of room

For $`0\le\delta\le1/256`$ take the four planes specified by one even block count or by an odd total count. Each contains three points of $D$ and one outside point. Each point of $D$ lies in three planes. Truncate the defining count for each plane to within $`4\sqrt n`$ of its fair mean, and renormalize. The conditional mass lost is at most $`2(3n/4)/(16n)=3/32\lt1/8`$. Thus the truncated law has density at most $`8/7`$ relative to the uniform plane law.

On each plane, **send a least likely parity cell to the outside point**. Their binary sum is a translation preserving that plane. Implement it by flipping the first sign of each indicated block in every tuple label of the plane. The new probability outside $D$ is at most $`1/4`$ and the density bound is unchanged. For an individual even block the other two parity bits remain fair and independent, so no translation is needed there. For odd total, symmetry makes the three singleton probabilities equal. The identity or a flip of the first signs in blocks one and two therefore suffices.

For the equal mixture $B$ of these four translated laws,

```math
 B(D^c)\le1/4,\qquad
 B(x)\le \frac34\frac87 P(x)=\frac67P(x)\quad(x\in D).
```

This costs at most $`4(8\sqrt n+1)`$ labels. No random translation is supplied at generation time.

## Use part of one pair

Let $J$ be the uniform law on the pair with the first two counts even. Thus $`J(x)=2P(x)`$ there. Keep both of these counts within $`4\sqrt n`$ of their means. The discarded $J$ mass is at most $`4\cdot2\cdot(n/4)/(16n)=1/8`$. Let $`M\le(8\sqrt n+1)^2`$ be the number of remaining tuples. Set

```math
 a=4\delta+\frac1{128n}\le\frac3{128},\qquad k=\lceil32aM\rceil .
```

We have $`1\le k\le M`$. Let $U$ be the union of the $k$ heaviest retained fibers under $J$. By averaging, $`\mu=J(U)\ge k/(2M)\ge16a`$. The ideal law $`W=J(\cdot\mid U)`$ needs $k$ tuple labels, with weights proportional to their cardinalities. On $D$,

```math
 aW(x)\le\frac{2a}{\mu}P(x)\le\frac18P(x).
```

Consequently $`Q=(1-a)B+aW`$ lies below $P$ throughout $D$, since $`6/7+1/8=55/56`$. Its only excess is outside. Hence

```math
 \mathrm{TV}(P,Q)=(1-a)B(D^c)
 \le\frac{1-a}4=\epsilon-\frac1{512n}.
```

After the finite replacements at the start the error is at most $`\epsilon-1/(1024n)`$. The size is $`O(\sqrt n+k)=O(\sqrt n+n\delta)`$, uniformly even if $`\delta`$ vanishes. The [Lean checks](SimplexCheck.lean) verify the selection, mixture cost and final TV calculation under the stated mass and pointwise bounds.

## Why check the placement after truncation

For $`n=9`$ the odd total window removes counts 1 and 27. It drops 27 words from $D$ and one from cell $111$. Its retained size is $`v=2^{26}-28`$. The three single-block planes each still have outside probability one quarter. The unshifted equal mixture has outside mass $`1/4+3/(2v)`$, exceeding the endpoint. This failure concerns the truncated base before adding any tuples. It illustrates why an order estimate on the truncation error alone does not certify the endpoint.

[windows.py](windows.py) verifies this example and another at $`n=34`$ even after finite penalties on the uncorrected base. It computes the exact integer normalizers after a power-of-two rescaling. For the whole-word TV check, each weighted label density relative to fair signs is rounded down to a multiple of $`2^{-96}`$. With $K$ labels this changes the integrated overlap by at most $`K2^{-96}`$. The computed upper TV bound certifies the successful lists, and subtracting this rounding allowance certifies the failed controls. The enumeration remembers the affected first sign in each flipped block, since after a flip the unmodified counts alone no longer determine the density.
